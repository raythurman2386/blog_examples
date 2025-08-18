# Environmental Monitoring Dashboard
# Source: 5-game-changing-geospatial-web-apps-you-can-create-with-python-in-2025.md
# Description: Real-time environmental data visualization on interactive maps

import folium
import requests


def fetch_air_quality_data(api_url):
    """
    Fetch air quality data from an API

    Args:
        api_url (str): API endpoint for air quality data

    Returns:
        dict: JSON response from API
    """
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching data: {e}")
        return None


def create_environmental_dashboard(
    data, output_file="air_quality_map.html", center_coords=[40.7128, -74.0060]
):
    """
    Create environmental monitoring dashboard with sensor data

    Args:
        data (dict): Environmental sensor data
        output_file (str): Output HTML file path
        center_coords (list): [latitude, longitude] for map center
    """
    # Create a Folium map
    m = folium.Map(location=center_coords, zoom_start=10)

    # Add air quality data to the map as circles
    if data and "sensors" in data:
        for sensor in data["sensors"]:
            # Color based on air quality value (red for high pollution)
            color = "red" if sensor.get("value", 0) > 50 else "green"

            folium.CircleMarker(
                location=[sensor["latitude"], sensor["longitude"]],
                radius=sensor["value"] * 0.5,  # Scale radius by air quality value
                popup=f"Air Quality: {sensor['value']}",
                color=color,
                fill=True,
                fill_color=color,
            ).add_to(m)

    # Save the map to an HTML file
    m.save(output_file)
    print(f"✅ Environmental dashboard saved as '{output_file}'")


def main():
    """Main function for environmental monitoring dashboard"""
    print("🌍 Real-Time Environmental Monitoring Dashboard")
    print("=" * 55)

    # Example API URL (replace with actual environmental data API)
    api_url = "https://api.example.com/air_quality"

    print(f"📡 Fetching environmental data from: {api_url}")

    # Fetch air quality data from API
    data = fetch_air_quality_data(api_url)

    if data:
        # New York coordinates as default
        ny_coords = [40.7128, -74.0060]

        print(f"📍 Creating dashboard centered on: {ny_coords}")
        create_environmental_dashboard(data, center_coords=ny_coords)

        print("\n🚀 Enhancements for 2025:")
        print("- Integration with IoT sensors")
        print("- Alerting system for threshold breaches")
        print("- Augmented Reality (AR) overlays")
    else:
        print("❌ No data available. Check API connectivity.")


if __name__ == "__main__":
    main()
