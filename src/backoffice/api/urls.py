from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *
from .ldviews import *
from rest_framework.routers import DefaultRouter, APIRootView
from rest_framework.response import Response
from rest_framework.reverse import reverse


class BackofficeAPIRootView(APIRootView):
    
    def get(self, request, *args, **kwargs):
        response = super().get(request, *args, **kwargs)
        data = dict(response.data)

        data['iso-plots'] = reverse('iso-plot-list', request=request)
        data['iso-profiles'] = reverse('iso-profile-list', request=request)
        data['iso-horizons'] = reverse('iso-horizon-list', request=request)
        data['iso-layers'] = reverse('iso-layer-list', request=request)
        data['iso-observations'] = reverse('iso-observation-list', request=request)

        data['iso-plot'] = reverse('iso-plot', kwargs={'plot_id': '<PLOT_ID>'}, request=request,)
        data['iso-profile'] = reverse('iso-profile', kwargs={'profile_id': '<PROFILE_ID>'}, request=request,)
        data['iso-horizon'] = reverse('iso-horizon', kwargs={'horizon_id': '<HORIZON_ID>'}, request=request, )
        data['iso-layer'] = reverse('iso-layer', kwargs={'layer_id': '<LAYER_ID>'}, request=request, )
        data['iso-land-use-observation'] = reverse( 'iso-land-use-observation', kwargs={'profile_id': '<PROFILE_ID>'},  request=request,)
        
        data['iso-lab-observation'] = reverse( 'iso-lab-observation', kwargs={'labdata_id': '<LABDATA_ID>', 'parameter': '<PARAMETER>'}, request=request,)
        data['iso-horizon-observation'] = reverse( 'iso-horizon-observation', kwargs={'horizon_id': '<HORIZON_ID>', 'parameter': '<PARAMETER>'}, request=request,)
        data['iso-taxonomyvalue'] = reverse('iso-taxonomy-value', kwargs={'taxonomy_id': '<TAXONOMY_ID>', 'value': '<VALUE>'}, request=request,)

        return Response(data)

router = DefaultRouter()
router.APIRootView = BackofficeAPIRootView
router.register(r'updatelayers', UpdateLayersViewSet, basename='updatelayers')
router.register(r'variogram', VariogramViewSet, basename='variogram')
router.register(r'xlsx-uploads', XLSxUploadViewSet)
router.register(r'projects', ProjectViewSet)
router.register(r'point-generals', PointGeneralViewSet)
router.register(r'landform-topographies', LandformTopographyViewSet)
router.register(r'climate-and-weathers', ClimateAndWeatherViewSet)
router.register(r'land-uses', LandUseViewSet)
router.register(r'surfaces', SurfaceViewSet)
router.register(r'surface-unevenness', SurfaceUnevennessViewSet)
router.register(r'point-layers', PointLayerViewSet)
router.register(r'layer-remnants', LayerRemnantsViewSet )
router.register(r'layer-coarse-fragments', LayerCoarseFragmentsViewSet)
router.register(r'layer-artefacts', LayerArtefactsViewSet)
router.register(r'layer-cracks', LayerCracksViewSet)
router.register(r'layer-matrix-colours', LayerMatrixColoursViewSet)
router.register(r'layer-lithogenic-variegates', LayerLithogenicVariegatesViewSet)
router.register(r'layer-redoximorphic', LayerRedoximorphicViewSet)
router.register(r'layer-coatings-bridges', LayerCoatingsBridgesViewSet)
router.register(r'layer-carbonates', LayerCarbonatesViewSet)
router.register(r'layer-gypsum', LayerGypsumViewSet)
router.register(r'layer-secondary-silica', LayerSecondarySilicaViewSet)
router.register(r'layer-consistences', LayerConsistenceViewSet)
router.register(r'layer-permafrost', LayerPermafrostViewSet) 
router.register(r'layer-organic-carbon', LayerOrganicCarbonViewSet)
router.register(r'layer-roots', LayerRootsViewSet)
router.register(r'layer-animal-activities', LayerAnimalActivityViewSet)
router.register(r'layer-human-alterations', LayerHumanAlterationsViewSet)
router.register(r'layer-degree-decomposition', LayerDegreeDecompositionViewSet)
router.register(r'layer-non-matrix-pores', LayerNonMatrixPoreViewSet)
router.register(r'layer-structures', LayerStructureViewSet)
router.register(r'lab-data', LabDataViewSet)
router.register(r'datasets', DatasetViewSet)
router.register(r'base-datasets', BaseDatasetViewSet)
router.register(r'photos', PhotoViewSet)
router.register(r'taxonomies', TaxonomyViewSet)
router.register(r'taxonomy-values', TaxonomyValueViewSet)
router.register(r'hydro-ptf-elaborations', HydroPtfElaborationViewSet)
router.register(r'hydro-ptf-prediction', HydroPtfPredictionViewSet, basename='hydro-ptf-prediction' )


urlpatterns = [
    path('iso-land-use-observation/<str:profile_id>/land-use/', LandUseObservationView.as_view(), name='iso-land-use-observation',),
    path('iso-plots/', LDPlotListView.as_view(), name='iso-plot-list',),
    path('iso-plot/<str:plot_id>/', LDPlotView.as_view(), name='iso-plot',),
    path('iso-profile/<str:profile_id>/', LDProfileView.as_view(), name='iso-profile',),
    path('iso-horizon/<str:horizon_id>/', LDHorizonView.as_view(), name="iso-horizon",),
    path('iso-layer/<str:layer_id>/', LDLayerView.as_view(), name='iso-layer',),
    path('iso-lab-observation/<str:labdata_id>/<str:parameter>/', LDLabObservationView.as_view(), name='iso-lab-observation',),
    path('iso-property/<str:code>/', LDPropertyView.as_view(), name='iso-property',),
    path('iso-procedures/<str:taxonomy_id>/<str:code>', LDProcedureView.as_view(), name='iso-procedure',),
    path('iso-horizon-observation/<str:horizon_id>/<str:parameter>/', LDHorizonObservationView.as_view(), name='iso-horizon-observation',),
    path('iso-profiles/', LDProfileListView.as_view(), name='iso-profile-list',),
    path('iso-horizons/', LDHorizonListView.as_view(), name='iso-horizon-list',),
    path('iso-layers/', LDLayerListView.as_view(), name='iso-layer-list',),
    path('iso-observations/', LDObservationListView.as_view(), name='iso-observation-list',),
    path('iso-taxonomy-value/<str:taxonomy_id>/<str:value>/', LDTaxonomyValueView.as_view(), name='iso-taxonomy-value',),
    path('', include(router.urls)),
]