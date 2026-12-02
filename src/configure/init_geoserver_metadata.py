"""Synchronize GeoNode metadata from MED-SIS BaseDataset via Django shell."""
import os
from collections import Counter
from django.db import transaction
from backoffice.models import BaseDataset
from geonode.base.models import TopicCategory
from geonode.layers.models import Dataset


def main():
    dry_run = os.environ.get('MEDSIS_DRY_RUN', '1') != '0'
    layer = os.environ.get('MEDSIS_LAYER', '')
    datasets = Dataset.objects.filter(workspace='geonode', store='backoffice')
    if layer:
        datasets = datasets.filter(name=layer)
    datasets = list(datasets.order_by('name'))
    if not datasets:
        raise SystemExit('ERROR: No matching datasets')
    counts = Counter()
    print(f'Mode: {"DRY RUN" if dry_run else "UPDATE"}; datasets: {len(datasets)}')
    for dataset in datasets:
        try:
            source = BaseDataset.objects.get(code=dataset.name)
            category = TopicCategory.objects.get(identifier=source.type)
            if not source.name or not source.abstract:
                raise ValueError('Missing title or abstract')
            changes = {}
            for field, value in [('title', source.name), ('abstract', source.abstract), ('category_id', category.pk)]:
                if getattr(dataset, field) != value:
                    changes[field] = value
            if not changes:
                counts['unchanged'] += 1
                print(f'UNCHANGED: {dataset.typename}')
                continue
            if not dry_run:
                with transaction.atomic(using=dataset._state.db):
                    for field, value in changes.items():
                        setattr(dataset, field, value)
                    dataset.save(update_fields=[('category' if f == 'category_id' else f) for f in changes])
                    dataset.refresh_from_db()
                    if any(getattr(dataset, f) != v for f, v in changes.items()):
                        raise RuntimeError('Metadata verification failed')
                with transaction.atomic(using=source._state.db):
                    setattr(source, 'geonode_id', dataset.id)
                    setattr(source, 'status', 'PUBLISHED')
                    source.save() 
            counts['changed'] += 1
            print(f'{"WOULD UPDATE" if dry_run else "UPDATED"}: {dataset.typename} [{", ".join(changes)}]')
        except (BaseDataset.DoesNotExist, TopicCategory.DoesNotExist) as exc:
            counts['missing'] += 1
            print(f'MISSING: {dataset.typename}: {exc}')
        except Exception as exc:
            counts['errors'] += 1
            print(f'ERROR: {dataset.typename}: {exc}')
    print(f'Summary: {"would_update" if dry_run else "updated"}={counts["changed"]}, unchanged={counts["unchanged"]}, missing={counts["missing"]}, errors={counts["errors"]}')
    if counts['missing'] or counts['errors']:
        raise SystemExit(1)


main()
