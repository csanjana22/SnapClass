import dlib
import numpy as np
import face_recognition_models
import streamlit as st
from PIL import ImageDraw, ImageFont


@st.cache_resource
def load_dlib_models():
    detector = dlib.get_frontal_face_detector() 


    sp = dlib.shape_predictor(
        face_recognition_models.pose_predictor_model_location()
    )

    facerec = dlib.face_recognition_model_v1(
        face_recognition_models.face_recognition_model_location()
    )

    return detector, sp, facerec

def get_face_embeddings(image_np):
    detector, sp, facerec = load_dlib_models()
    faces = detector(image_np, 1)

    encodings= []

    for face in faces:
        shape = sp(image_np, face)
        face_descriptor = facerec.compute_face_descriptor(image_np, shape, 1) #128 embedding

        encodings.append(np.array(face_descriptor))
    return encodings

def get_face_embeddings_with_locations(image_np):
    detector, sp, facerec = load_dlib_models()
    faces = detector(image_np, 1)

    encodings = []
    locations = []

    for face in faces:
        shape = sp(image_np, face)
        face_descriptor = facerec.compute_face_descriptor(image_np, shape, 1) #128 embedding

        encodings.append(np.array(face_descriptor))
        locations.append((face.left(), face.top(), face.right(), face.bottom()))
    return encodings, locations

def predict_attendance(class_image_np, enrolled_students):
    encodings, locations = get_face_embeddings_with_locations(class_image_np)

    detected_student = {}
    face_analyses = []

    # Map enrolled student IDs to their stored face embeddings
    candidate_embeddings = {}
    for node in enrolled_students:
        student = node.get('students')
        if student and student.get('face_embedding'):
            candidate_embeddings[int(student['student_id'])] = np.array(student['face_embedding'])

    resemblance_threshold = 0.6

    for encoding, loc in zip(encodings, locations):
        best_sid = None
        best_score = float('inf')  # Euclidean distance, lower is better

        # Compare face encoding with all enrolled candidates
        for sid, stored_emb in candidate_embeddings.items():
            dist = np.linalg.norm(stored_emb - encoding)
            if dist < best_score:
                best_score = dist
                best_sid = sid

        if best_sid is not None and best_score <= resemblance_threshold:
            detected_student[best_sid] = True
            face_analyses.append({
                "box": loc,
                "student_id": best_sid,
                "confidence_distance": float(best_score)
            })
        else:
            face_analyses.append({
                "box": loc,
                "student_id": None,
                "confidence_distance": float(best_score) if best_sid is not None else None
            })

    # Return structure matching the caller, using candidate list as all_students
    all_students_ids = sorted(list(candidate_embeddings.keys()))
    return detected_student, all_students_ids, len(encodings), face_analyses

def annotate_image_with_detections(image_pil, face_analyses, student_name_map):
    annotated_img = image_pil.copy()
    draw = ImageDraw.Draw(annotated_img)
    
    # Try to load a clean sans-serif font, or fall back to default
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except IOError:
        font = ImageFont.load_default()
        
    for analysis in face_analyses:
        left, top, right, bottom = analysis["box"]
        student_id = analysis["student_id"]
        is_recognized = student_id is not None
        
        # Color palette: Emerald/Green for recognized, Red for unrecognized
        color = "#10B981" if is_recognized else "#EF4444"
        
        # Draw a thick, bounding rectangle
        draw.rectangle([left, top, right, bottom], outline=color, width=4)
        
        # Text label
        if is_recognized:
            name = student_name_map.get(student_id, f"ID: {student_id}")
            label = f" {name} "
        else:
            label = " Unrecognized "
            
        # Draw the label background and text using safe APIs
        try:
            text_bbox = draw.textbbox((left, top - 25), label, font=font)
            draw.rectangle(text_bbox, fill=color)
            draw.text((left, top - 25), label, fill="#FFFFFF", font=font)
        except AttributeError:
            draw.rectangle([left, top - 20, right, top], fill=color)
            draw.text((left + 5, top - 18), label, fill="#FFFFFF")
            
    return annotated_img


def validate_face_quality(image_np):
    import cv2
    # 1. Convert to grayscale for blur and brightness analysis
    gray = cv2.cvtColor(image_np, cv2.COLOR_RGB2GRAY)
    
    # 2. Brightness Check
    mean_brightness = np.mean(gray)
    if mean_brightness < 50.0:
        return False, "The photo is too dark. Please ensure there is adequate lighting."
        
    # 3. Blur Check
    # Calculate Laplacian variance
    laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
    if laplacian_var < 30.0:
        return False, "The photo is blurry. Please hold the camera still and retake the photo."
        
    # 4. Face Size Check
    detector, sp, facerec = load_dlib_models()
    faces = detector(image_np, 1)
    if not faces:
        return False, "No face detected in the photo. Please center your face in the frame."
        
    face = faces[0]
    face_width = face.right() - face.left()
    face_height = face.bottom() - face.top()
    
    img_height, img_width = image_np.shape[:2]
    face_area = face_width * face_height
    img_area = img_width * img_height
    area_ratio = face_area / img_area
    
    if face_width < 100 or face_height < 100 or area_ratio < 0.05:
        return False, "The face in the photo is too small. Please move closer to the camera."
        
    return True, ""

