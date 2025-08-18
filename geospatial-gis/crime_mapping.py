# Interactive Crime Mapping Application
# Source: 5-game-changing-geospatial-web-apps-you-can-create-with-python-in-2025.md
# Description: Visualize crime data on an interactive map using Folium

import folium
import geopandas as gpd


def create_crime_map(
    crime_data_file, output_file="crime_map.html", center_coords=[34.0522, -118.2437]
):
    """
    Create an interactive crime map from GeoJSON data

    Args:
        crime_data_file (str): Path to crime data GeoJSON file
        output_file (str): Output HTML file path
        center_coords (list): [latitude, longitude] for map center
    """
    try:
        # Load crime data from a GeoJSON file
        crime_data = gpd.read_file(crime_data_file)

        # Create a Folium map centered on the city
        m = folium.Map(location=center_coords, zoom_start=12)

        # Add crime data to the map as markers
        for idx, row in crime_data.iterrows():
            folium.Marker(
                [row["geometry"].y, row["geometry"].x], popup=row["crime_type"]
            ).add_to(m)

        # Save the map to an HTML file
        m.save(output_file)
        print(f"✅ Crime map saved as '{output_file}'")

    except Exception as e:
        print(f"❌ Error creating crime map: {e}")


def main():
    """Example usage of the crime mapping function"""
    print("🗺️ Interactive Crime Mapping Application")
    print("=" * 50)

    # Example usage (requires crime_data.geojson file)
    crime_data_file = "crime_data.geojson"
    output_file = "interactive_crime_map.html"

    # Los Angeles coordinates as default
    la_coords = [34.0522, -118.2437]

    print(f"📁 Loading crime data from: {crime_data_file}")
    print(f"📍 Map center: {la_coords}")

    create_crime_map(crime_data_file, output_file, la_coords)

    print("\n💡 Enhancements for 2025:")
    print("- Real-time data integration")
    print("- Predictive policing with ML")
    print("- 3D mapping with pydeck")


if __name__ == "__main__":
    main()
