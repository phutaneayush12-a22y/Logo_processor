import cv2
import numpy as np
from PIL import Image
import os

def read_image(file_path: str):
    """
    Read image using OpenCV
    """
    img = cv2.imread(file_path)
    if img is None:
        raise ValueError("Could not read image file")
    return img

def save_image(img, file_path: str):
    """
    Save image to disk
    """
    cv2.imwrite(file_path, img)

def create_silhouette(img, output_path: str):
    """
    Create silhouette (solid filled shape without internal details)
    Steps:
    1. Convert to grayscale
    2. Apply binary threshold
    3. Morphological operations to fill holes
    4. Remove small noise
    """
    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Apply binary threshold
    _, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    
    # Morphological closing to fill small holes
    kernel = np.ones((5,5), np.uint8)
    silhouette = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)
    
    # Remove small noise
    silhouette = cv2.morphologyEx(silhouette, cv2.MORPH_OPEN, kernel)
    
    # Save result
    save_image(silhouette, output_path)
    return output_path

def create_edge_detection(img, output_path: str):
    """
    Create edge/border image (lines only, no fill)
    Steps:
    1. Convert to grayscale
    2. Apply Gaussian blur to reduce noise
    3. Apply Canny edge detection
    """
    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Apply Gaussian blur
    blurred = cv2.GaussianBlur(gray, (5,5), 1.4)
    
    # Canny edge detection
    edges = cv2.Canny(blurred, 50, 150)
    
    # Invert for white lines on black background (optional)
    # edges = cv2.bitwise_not(edges)
    
    # Save result
    save_image(edges, output_path)
    return output_path

def create_grayscale(img, output_path: str):
    """
    Create grayscale version of original image
    """
    # Convert to grayscale
    grayscale = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Save result
    save_image(grayscale, output_path)
    return output_path

def process_all_transformations(input_path: str, output_dir: str):
    """
    Run all three transformations and return output paths
    """
    # Read original image
    img = read_image(input_path)
    
    # Generate output paths
    silhouette_path = os.path.join(output_dir, "silhouette.png")
    edge_path = os.path.join(output_dir, "border.png")
    grayscale_path = os.path.join(output_dir, "grayscale.png")
    
    # Apply transformations
    create_silhouette(img, silhouette_path)
    create_edge_detection(img, edge_path)
    create_grayscale(img, grayscale_path)
    
    return {
        "silhouette": silhouette_path,
        "border": edge_path,
        "grayscale": grayscale_path
    }