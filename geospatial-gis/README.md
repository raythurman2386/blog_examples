# Geospatial & GIS Scripts

This directory contains scripts for geographic information systems, mapping applications, and spatial data analysis extracted from blog posts.

## Scripts

### 🗺️ `crime_mapping.py`
**Source:** `5-game-changing-geospatial-web-apps-you-can-create-with-python-in-2025.md`

Interactive crime mapping application using Folium for visualizing crime data on maps.

**Features:**
- GeoJSON data loading with GeoPandas
- Interactive map generation with Folium
- Customizable map center and zoom levels
- Crime hotspot visualization

**Requirements:**
```bash
pip install folium geopandas
```

**Usage:**
```bash
python crime_mapping.py
```

**Data Format:**
Expects GeoJSON file with crime data containing:
- `geometry`: Point coordinates
- `crime_type`: Type of crime for popup display

### 🌍 `environmental_monitoring.py`
**Source:** `5-game-changing-geospatial-web-apps-you-can-create-with-python-in-2025.md`

Real-time environmental data visualization dashboard with sensor data overlay.

**Features:**
- API data fetching with requests
- Dynamic sensor visualization
- Color-coded air quality indicators
- Scalable marker sizing based on values

**Requirements:**
```bash
pip install folium requests
```

**Usage:**
```bash
python environmental_monitoring.py
```

**API Data Format:**
Expected JSON structure:
```json
{
  "sensors": [
    {
      "latitude": 40.7128,
      "longitude": -74.0060,
      "value": 45
    }
  ]
}
```

### 🚜 `precision_agriculture_ndvi.py`
**Source:** `5-game-changing-geospatial-web-apps-you-can-create-with-python-in-2025.md`

NDVI (Normalized Difference Vegetation Index) analysis for precision agriculture applications.

**Features:**
- Satellite imagery processing with Rasterio
- NDVI calculation from Red and NIR bands
- Vegetation health analysis and statistics
- AI-powered farming recommendations
- Comprehensive reporting

**Requirements:**
```bash
pip install rasterio numpy
```

**Usage:**
```bash
python precision_agriculture_ndvi.py
```

**Input Format:**
- Satellite imagery in GeoTIFF format
- Band 1: Red channel
- Band 2: Near-Infrared (NIR) channel

## Key Geospatial Concepts

### NDVI Analysis
The precision agriculture script demonstrates:
- Spectral index calculation
- Vegetation health assessment
- Threshold-based classification
- Statistical analysis of raster data

### Interactive Mapping
Crime mapping and environmental monitoring showcase:
- Dynamic marker placement
- Custom popup content
- Responsive map interactions
- Data-driven visualizations

### Spatial Data Processing
All scripts demonstrate:
- Coordinate system handling
- Geometry operations
- Spatial data formats (GeoJSON, GeoTIFF)
- Map projection considerations

## Enhancement Opportunities

### 2025 Technology Integration

**Real-time Data:**
- IoT sensor integration
- Live API connections
- Streaming data processing
- WebSocket implementations

**AI-Powered Features:**
- Predictive analytics
- Pattern recognition
- Automated insights
- Machine learning integration

**Advanced Visualization:**
- 3D mapping with pydeck
- Augmented Reality overlays
- Time-series animations
- Interactive dashboards

## Application Areas

### Smart Cities
- Traffic flow analysis
- Urban planning visualization
- Infrastructure monitoring
- Public safety mapping

### Environmental Science
- Climate data analysis
- Pollution tracking
- Ecosystem monitoring
- Natural disaster response

### Agriculture
- Crop health monitoring
- Yield prediction
- Irrigation optimization
- Pest detection

### Emergency Response
- Disaster mapping
- Resource allocation
- Evacuation planning
- Risk assessment

## Data Sources

### Public APIs
- OpenWeatherMap for weather data
- NASA for satellite imagery
- USGS for geographic data
- Local government crime databases

### Satellite Imagery
- Landsat collections
- Sentinel missions
- Commercial providers
- Drone imagery

### Sensor Networks
- Air quality monitoring stations
- Weather station networks
- Agricultural IoT devices
- Environmental sensors

## Best Practices

### Performance Optimization
- Efficient data loading strategies
- Spatial indexing for large datasets
- Caching mechanisms
- Progressive data loading

### Data Quality
- Coordinate system validation
- Missing data handling
- Outlier detection
- Data consistency checks

### Security Considerations
- API key management
- Data privacy compliance
- Access control implementation
- Secure data transmission

## Dependencies

Core geospatial packages:
```bash
pip install folium geopandas rasterio shapely requests numpy pandas matplotlib
```

Additional packages for advanced features:
```bash
pip install pydeck cartopy contextily plotly dash
```
