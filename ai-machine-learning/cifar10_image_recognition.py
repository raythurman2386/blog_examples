# TensorFlow Image Recognition Model - CIFAR-10 CNN
# Source: building-a-simple-image-recognition-model-with-tensorflow.md
# Description: Simple convolutional neural network for image classification using CIFAR-10 dataset

import tensorflow as tf
from tensorflow import keras


def load_and_preprocess_data():
    """Load and normalize the CIFAR-10 dataset"""
    # Load the CIFAR-10 dataset
    (train_images, train_labels), (test_images, test_labels) = (
        keras.datasets.cifar10.load_data()
    )

    # Normalize pixel values to be between 0 and 1
    train_images, test_images = train_images / 255.0, test_images / 255.0

    return (train_images, train_labels), (test_images, test_labels)


def build_cnn_model():
    """Build a simple CNN architecture for image classification"""
    model = keras.models.Sequential(
        [
            # First convolutional layer with 32 filters
            keras.layers.Conv2D(32, (3, 3), activation="relu", input_shape=(32, 32, 3)),
            keras.layers.MaxPooling2D((2, 2)),
            # Second convolutional layer with 64 filters
            keras.layers.Conv2D(64, (3, 3), activation="relu"),
            keras.layers.MaxPooling2D((2, 2)),
            # Third convolutional layer with 64 filters
            keras.layers.Conv2D(64, (3, 3), activation="relu"),
            # Flatten the output for dense layers
            keras.layers.Flatten(),
            # Dense layers for classification
            keras.layers.Dense(64, activation="relu"),
            keras.layers.Dense(10),  # 10 classes in CIFAR-10
        ]
    )

    return model


def compile_model(model):
    """Compile the model with optimizer, loss function, and metrics"""
    model.compile(
        optimizer="adam",
        loss=tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True),
        metrics=["accuracy"],
    )
    return model


def train_model(model, train_images, train_labels, epochs=10):
    """Train the model on the training data"""
    print(f"Training model for {epochs} epochs...")
    history = model.fit(train_images, train_labels, epochs=epochs)
    return history


def evaluate_model(model, test_images, test_labels):
    """Evaluate the model on test data"""
    test_loss, test_acc = model.evaluate(test_images, test_labels, verbose=2)
    print(f"\nTest accuracy: {test_acc:.4f}")
    return test_loss, test_acc


def main():
    """Main function to run the image recognition pipeline"""
    print("🖼️ Building Simple Image Recognition Model with TensorFlow")
    print("=" * 60)

    # Load and preprocess data
    print("📁 Loading CIFAR-10 dataset...")
    (train_images, train_labels), (test_images, test_labels) = (
        load_and_preprocess_data()
    )
    print(f"Training images shape: {train_images.shape}")
    print(f"Test images shape: {test_images.shape}")

    # Build the model
    print("\n🏗️ Building CNN architecture...")
    model = build_cnn_model()

    # Compile the model
    print("⚙️ Compiling model...")
    model = compile_model(model)

    # Display model summary
    print("\n📋 Model Summary:")
    model.summary()

    # Train the model
    print("\n🎯 Training model...")
    history = train_model(model, train_images, train_labels, epochs=10)

    # Evaluate the model
    print("\n📊 Evaluating model...")
    test_loss, test_acc = evaluate_model(model, test_images, test_labels)

    # Save the model
    model_filename = "cifar10_cnn_model.h5"
    model.save(model_filename)
    print(f"\n💾 Model saved as '{model_filename}'")

    print("\n✅ Image recognition model training complete!")
    print("💡 Tip: Try incorporating multithreading to speed up training process!")


if __name__ == "__main__":
    main()
