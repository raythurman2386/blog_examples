# Precision Agriculture NDVI Analysis
# Source: 5-game-changing-geospatial-web-apps-you-can-create-with-python-in-2025.md
# Description: Calculate NDVI from satellite imagery for agricultural analysis

import numpy as np
import rasterio


def calculate_ndvi(satellite_image_path):
    """
    Calculate Normalized Difference Vegetation Index (NDVI) from satellite imagery

    Args:
        satellite_image_path (str): Path to satellite image file

    Returns:
        numpy.ndarray: NDVI values
    """
    try:
        # Open a raster file (e.g., satellite imagery)
        with rasterio.open(satellite_image_path) as src:
            # Read the raster bands into numpy arrays
            # Assumes Red is band 1, NIR is band 2
            red = src.read(1).astype("float64")
            nir = src.read(2).astype("float64")

            # Calculate the Normalized Difference Vegetation Index (NDVI)
            # Add a small epsilon to avoid division by zero
            ndvi = np.where((nir + red) > 0, (nir - red) / (nir + red), 0)

            # Print some statistics about the NDVI
            print("📊 NDVI Statistics:")
            print(f"   Mean NDVI: {np.mean(ndvi):.2f}")
            print(f"   Max NDVI: {np.max(ndvi):.2f}")
            print(f"   Min NDVI: {np.min(ndvi):.2f}")
            print(f"   Std NDVI: {np.std(ndvi):.2f}")

            return ndvi

    except Exception as e:
        print(f"❌ Error calculating NDVI: {e}")
        return None


def analyze_vegetation_health(ndvi):
    """
    Analyze vegetation health based on NDVI values

    Args:
        ndvi (numpy.ndarray): NDVI values

    Returns:
        dict: Vegetation health analysis
    """
    if ndvi is None:
        return None

    # NDVI interpretation thresholds
    healthy_vegetation = np.sum(ndvi > 0.6)
    moderate_vegetation = np.sum((ndvi > 0.3) & (ndvi <= 0.6))
    sparse_vegetation = np.sum((ndvi > 0.1) & (ndvi <= 0.3))
    no_vegetation = np.sum(ndvi <= 0.1)

    total_pixels = ndvi.size

    analysis = {
        "healthy_vegetation_percent": (healthy_vegetation / total_pixels) * 100,
        "moderate_vegetation_percent": (moderate_vegetation / total_pixels) * 100,
        "sparse_vegetation_percent": (sparse_vegetation / total_pixels) * 100,
        "no_vegetation_percent": (no_vegetation / total_pixels) * 100,
        "total_pixels": total_pixels,
    }

    return analysis


def generate_recommendations(analysis):
    """
    Generate farming recommendations based on NDVI analysis

    Args:
        analysis (dict): Vegetation health analysis

    Returns:
        list: Farming recommendations
    """
    recommendations = []

    if analysis is None:
        return ["Unable to generate recommendations due to analysis error."]

    healthy_percent = analysis["healthy_vegetation_percent"]
    sparse_percent = analysis["sparse_vegetation_percent"]
    no_vegetation_percent = analysis["no_vegetation_percent"]

    if healthy_percent > 70:
        recommendations.append("🌱 Excellent crop health! Continue current practices.")
    elif healthy_percent > 50:
        recommendations.append("🌿 Good crop health with room for improvement.")
    else:
        recommendations.append("⚠️ Crop health needs attention.")

    if sparse_percent > 20:
        recommendations.append("💧 Consider increasing irrigation in sparse areas.")

    if no_vegetation_percent > 15:
        recommendations.append(
            "🌾 Investigate bare soil areas for potential replanting."
        )
        recommendations.append("🔍 Check for pest damage or soil issues.")

    if healthy_percent < 30:
        recommendations.append("🧪 Recommend soil testing and nutrient analysis.")
        recommendations.append("🚜 Consider precision fertilizer application.")

    return recommendations


def main():
    """Main function for precision agriculture NDVI analysis"""
    print("🚜 Precision Agriculture NDVI Analysis Tool")
    print("=" * 50)

    # Example satellite image file (replace with actual file path)
    satellite_image_path = "satellite_image.tif"

    print(f"🛰️ Analyzing satellite imagery: {satellite_image_path}")

    # Calculate NDVI
    ndvi = calculate_ndvi(satellite_image_path)

    if ndvi is not None:
        # Analyze vegetation health
        print("\n🔍 Analyzing vegetation health...")
        analysis = analyze_vegetation_health(ndvi)

        if analysis:
            print("\n📈 Vegetation Health Analysis:")
            print(
                f"   Healthy vegetation: {analysis['healthy_vegetation_percent']:.1f}%"
            )
            print(
                f"   Moderate vegetation: {analysis['moderate_vegetation_percent']:.1f}%"
            )
            print(f"   Sparse vegetation: {analysis['sparse_vegetation_percent']:.1f}%")
            print(f"   No vegetation: {analysis['no_vegetation_percent']:.1f}%")

            # Generate recommendations
            print("\n💡 AI-Powered Farming Recommendations:")
            recommendations = generate_recommendations(analysis)
            for i, rec in enumerate(recommendations, 1):
                print(f"   {i}. {rec}")

        print("\n🚀 Enhancements for 2025:")
        print("- Drone integration for high-resolution mapping")
        print("- AI-powered recommendations")
        print("- Integration with farm management systems")
    else:
        print("❌ Unable to process satellite imagery. Check file path and format.")


if __name__ == "__main__":
    main()
