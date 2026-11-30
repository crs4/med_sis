<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<StyledLayerDescriptor version="1.0.0" xsi:schemaLocation="http://www.opengis.net/sld StyledLayerDescriptor.xsd" xmlns="http://www.opengis.net/sld" xmlns:ogc="http://www.opengis.net/ogc" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
    <NamedLayer>
        <Name>available_phosphorus_content_medium_texture</Name>
        <UserStyle>
            <Title>Available Phosphorus (P) content medium texture (mg/kg)</Title>
            <FeatureTypeStyle>
                <Rule>
                    <Name>Low</Name>
                    <Filter xmlns="http://www.opengis.net/ogc">
                        <And>
                            <Or>
                                <ogc:PropertyIsEqualTo>
                                    <ogc:PropertyName>texture_id</ogc:PropertyName>
                                    <Literal>TEXTURE_CLASSES:SI</Literal>
                                </ogc:PropertyIsEqualTo>
                                <ogc:PropertyIsEqualTo>
                                    <ogc:PropertyName>texture_id</ogc:PropertyName>
                                    <Literal>TEXTURE_CLASSES:SIL</Literal>
                                </ogc:PropertyIsEqualTo>
                                <ogc:PropertyIsEqualTo>
                                    <ogc:PropertyName>texture_id</ogc:PropertyName>
                                    <Literal>TEXTURE_CLASSES:L</Literal>
                                </ogc:PropertyIsEqualTo>
                                <ogc:PropertyIsEqualTo>
                                    <ogc:PropertyName>texture_id</ogc:PropertyName>
                                    <Literal>TEXTURE_CLASSES:SICL</Literal>
                                </ogc:PropertyIsEqualTo>
                            </Or>  
                            <PropertyIsGreaterThanOrEqualTo>
                                <PropertyName>value</PropertyName>
                                <Literal>0</Literal>
                            </PropertyIsGreaterThanOrEqualTo>
                            <PropertyIsLessThanOrEqualTo>
                                <PropertyName>value</PropertyName>
                                <Literal>8</Literal>
                            </PropertyIsLessThanOrEqualTo>
                        </And>
                    </Filter>
                    <PointSymbolizer>
                        <Graphic>
                            <Mark>
                                <WellKnownName>circle</WellKnownName>
                                <Fill>
                                    <CssParameter name="fill">#F72626</CssParameter>
                                    <CssParameter name="fill-opacity">1</CssParameter>
                                </Fill>
                                <Stroke>
                                    <CssParameter name="stroke">#777777</CssParameter>
                                    <CssParameter name="stroke-width">2</CssParameter>
                                    <CssParameter name="stroke-opacity">1</CssParameter>
                                </Stroke>
                            </Mark>
                            <Size>14</Size>
                        </Graphic>
                    </PointSymbolizer>
                </Rule>
                <Rule>
                    <Name>Sufficent</Name>
                    <Filter xmlns="http://www.opengis.net/ogc">
                        <And>
                            <Or>
                                <ogc:PropertyIsEqualTo>
                                    <ogc:PropertyName>texture_id</ogc:PropertyName>
                                    <Literal>TEXTURE_CLASSES:SI</Literal>
                                </ogc:PropertyIsEqualTo>
                                <ogc:PropertyIsEqualTo>
                                    <ogc:PropertyName>texture_id</ogc:PropertyName>
                                    <Literal>TEXTURE_CLASSES:SIL</Literal>
                                </ogc:PropertyIsEqualTo>
                                <ogc:PropertyIsEqualTo>
                                    <ogc:PropertyName>texture_id</ogc:PropertyName>
                                    <Literal>TEXTURE_CLASSES:L</Literal>
                                </ogc:PropertyIsEqualTo>
                                <ogc:PropertyIsEqualTo>
                                    <ogc:PropertyName>texture_id</ogc:PropertyName>
                                    <Literal>TEXTURE_CLASSES:SICL</Literal>
                                </ogc:PropertyIsEqualTo>
                            </Or>  
                            <PropertyIsGreaterThanOrEqualTo>
                                <PropertyName>value</PropertyName>
                                <Literal>8</Literal>
                            </PropertyIsGreaterThanOrEqualTo>
                            <PropertyIsLessThanOrEqualTo>
                                <PropertyName>value</PropertyName>
                                <Literal>12</Literal>
                            </PropertyIsLessThanOrEqualTo>
                        </And>
                    </Filter>
                    <PointSymbolizer>
                        <Graphic>
                            <Mark>
                                <WellKnownName>circle</WellKnownName>
                                <Fill>
                                    <CssParameter name="fill">#41ED31</CssParameter>
                                    <CssParameter name="fill-opacity">1</CssParameter>
                                </Fill>
                                <Stroke>
                                    <CssParameter name="stroke">#777777</CssParameter>
                                    <CssParameter name="stroke-width">2</CssParameter>
                                    <CssParameter name="stroke-opacity">1</CssParameter>
                                </Stroke>
                            </Mark>
                            <Size>14</Size>
                        </Graphic>
                    </PointSymbolizer>
                </Rule>
                <Rule>
                    <Name>High</Name>
                    <Filter xmlns="http://www.opengis.net/ogc">
                        <And>
                            <Or>
                                <ogc:PropertyIsEqualTo>
                                    <ogc:PropertyName>texture_id</ogc:PropertyName>
                                    <Literal>TEXTURE_CLASSES:SI</Literal>
                                </ogc:PropertyIsEqualTo>
                                <ogc:PropertyIsEqualTo>
                                    <ogc:PropertyName>texture_id</ogc:PropertyName>
                                    <Literal>TEXTURE_CLASSES:SIL</Literal>
                                </ogc:PropertyIsEqualTo>
                                <ogc:PropertyIsEqualTo>
                                    <ogc:PropertyName>texture_id</ogc:PropertyName>
                                    <Literal>TEXTURE_CLASSES:L</Literal>
                                </ogc:PropertyIsEqualTo>
                                <ogc:PropertyIsEqualTo>
                                    <ogc:PropertyName>texture_id</ogc:PropertyName>
                                    <Literal>TEXTURE_CLASSES:SICL</Literal>
                                </ogc:PropertyIsEqualTo>
                            </Or>  
                            <PropertyIsGreaterThan>
                                <PropertyName>value</PropertyName>
                                <Literal>12</Literal>
                            </PropertyIsGreaterThan>
                        </And>
                    </Filter>
                    <PointSymbolizer>
                        <Graphic>
                            <Mark>
                                <WellKnownName>circle</WellKnownName>
                                <Fill>
                                    <CssParameter name="fill">#2649F7</CssParameter>
                                    <CssParameter name="fill-opacity">1</CssParameter>
                                </Fill>
                                <Stroke>
                                    <CssParameter name="stroke">#777777</CssParameter>
                                    <CssParameter name="stroke-width">2</CssParameter>
                                    <CssParameter name="stroke-opacity">1</CssParameter>
                                </Stroke>
                            </Mark>
                            <Size>14</Size>
                        </Graphic>
                    </PointSymbolizer>
                </Rule>
            </FeatureTypeStyle>
        </UserStyle>
    </NamedLayer>
</StyledLayerDescriptor>