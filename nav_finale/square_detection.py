# Source - https://stackoverflow.com/a/64977522
# Posted by fmw42
# Retrieved 2026-10-28, License - CC BY-SA 4.0
from numpy import average
import cv2
import numpy as np
from collections import Counter
import time

# Source - https://stackoverflow.com/q/64969715
# Posted by Mads, modified by community. See post 'Timeline' for change history
# Retrieved 2026-10-28, License - CC BY-SA 4.0

from transformers import TrOCRProcessor, VisionEncoderDecoderModel
import move_matal
# Source - https://stackoverflow.com/a/35967816
# Posted by MSeifert, modified by community. See post 'Timeline' for change history
# Retrieved 2026-10-29, License - CC BY-SA 3.0



import operator

def capture_image():
    vc = cv2.VideoCapture(2)
    vc.set(3, 1280)
    vc.set(4, 720)
    rval, frame = vc.read()
    rval, frame = vc.read()
    rval, frame = vc.read()
    rval, frame = vc.read()
    for i in range (2):
        rval, frame = vc.read()

        image_name = fr"/home/perry/code/stepper_file/nav_finale/camera_pic/" + str(i) + ".jpg"
        cv2.imwrite(image_name , frame)
        matal_stepper = move_matal.MatalStepper()
        matal_stepper.step(2)
        time.sleep(0.5)


def remove_color(image, floor_scale=0.92, max_floor_ratio=0.55, target_p98=245.0, wb_strength=0.20):
    img_f = image.astype(np.float32)

    #estimation of the ambiant color from the image:
    # remove the super bright or super dark hues in the pic.
    # take an avg about the value of the pixels in the pic.
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    neutral = (hsv[:, :, 1] < 45) & (hsv[:, :, 2] > 60) & (hsv[:, :, 2] < 245)
    if np.count_nonzero(neutral) > 500:
        avg = np.mean(img_f[neutral], axis=0)
    else:
        avg = np.mean(img_f, axis=(0, 1))

    # remove the ambient from the pic, moving it towards gray color.
    gray = float(np.mean(avg))
    eff_avg = wb_strength * avg + (1.0 - wb_strength) * gray
    balanced = img_f * (gray / np.maximum(eff_avg, 1.0))

    #
    v_chan = np.max(balanced, axis=2)
    p_high = float(np.percentile(v_chan, 98))
    p_floor = min(float(np.mean(v_chan)) * floor_scale, p_high * max_floor_ratio)
    if p_high - p_floor < 40.0:
        p_floor = max(0.0, p_high - 120.0)

    stretched = (balanced - p_floor) * (target_p98 / max(p_high - p_floor, 1.0))
    return np.clip(stretched, 0.0, 255.0).astype(np.uint8)


def password(image,model,processor):

    #start = timeit.timeit()
    
    pixel_values = processor(image, return_tensors="pt").pixel_values    
    return_dict = model.generate(pixel_values, output_scores=True, return_dict_in_generate=True, max_length = 20,num_beams=4)    
    ids, scores = return_dict['sequences'], return_dict['sequences_scores']
    generated_text = processor.batch_decode(ids, skip_special_tokens=True)[0]

    
    #print("elapsed time:", (timeit.timeit()-start))
    #confidence = torch.exp(scores[0])
    #print("confidence = " , (confidence))
    print("generated text = " + generated_text)

    split_text = generated_text.split()
    real_text = sorted(split_text, key = len, reverse = True)[0]
    
    return(real_text)


def apply_mask(image):
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    lower = np.array([20, 50, 150])
    upper = np.array([45, 255, 255])

    mask = cv2.inRange(hsv, lower, upper)
    return mask


def is_note_contour(cnt, raw_mask, min_area=4000, max_aspect=1.60, min_extent=0.65, min_solidity=0.80, min_fill=0.55):
    area = cv2.contourArea(cnt)
    if area <= min_area:
        return None

    rect = cv2.minAreaRect(cnt)
    w_box, h_box = rect[1]
    if h_box <= 0 or w_box <= 0:
        return None

    aspect = max(w_box, h_box) / min(w_box, h_box)
    if aspect >= max_aspect:
        return None

    extent = area / (w_box * h_box)
    if extent < min_extent:
        return None

    hull_area = cv2.contourArea(cv2.convexHull(cnt))
    if hull_area <= 0 or (area / hull_area) < min_solidity:
        return None

    x, y, w, h = cv2.boundingRect(cnt)
    roi_mask = raw_mask[y:y + h, x:x + w]
    contour_mask = np.zeros((h, w), dtype=np.uint8)
    cv2.drawContours(contour_mask, [cnt - [x, y]], -1, 255, -1)
    contour_pixels = cv2.countNonZero(contour_mask)
    if contour_pixels == 0:
        return None

    fill_ratio = cv2.countNonZero(cv2.bitwise_and(roi_mask, contour_mask)) / contour_pixels
    if fill_ratio < min_fill:
        return None

    return np.int32(cv2.boxPoints(rect))


def find_squares(img, show_debug=True):
    raw_mask = apply_mask(img)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (15, 15))
    mask = cv2.morphologyEx(raw_mask, cv2.MORPH_CLOSE, kernel)
    contours, _hierarchy = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if show_debug:
        cv2.imshow("mask", mask)
        cv2.waitKey(0)

    squares = []
    for cnt in contours:
        box = is_note_contour(cnt, raw_mask)
        if box is not None:
            squares.append(box)
    return squares


def has_note(image, normalize=True):
    """Return True if at least one sticky note (פיתקית) is detected in the image."""
    processed = remove_color(image) if normalize else image
    return len(find_squares(processed, show_debug=False)) > 0


import os


def run_detection(directory_in_str, model, processor, show_debug=False):
    directory = os.fsencode(directory_in_str)
    passwords = []

    for image_path in os.listdir(directory):
        image_full_path = str(directory_in_str) + str("/") + str(image_path)[2:-1]
        image = cv2.imread(image_full_path)
        if image is None:
            raise FileNotFoundError(f"Could not find image at {image_full_path}")

        normalized_image = remove_color(image)
        squares = find_squares(normalized_image, show_debug=show_debug)

        if show_debug:
            display_img = image.copy()
            cv2.drawContours(display_img, squares, -1, (0, 255, 0), 3)
            cv2.imshow("image", display_img)
            cv2.waitKey(0)

        for square in squares:
            dummy = [[square[j][i] for j in range(len(square))] for i in range(len(square[0]))]
            y1, y2 = max(0, min(dummy[1])), max(dummy[1])
            x1, x2 = max(0, min(dummy[0])), max(dummy[0])

            crop_img = image[y1:y2, x1:x2]
            crop_norm = normalized_image[y1:y2, x1:x2]
            h, w = crop_img.shape[:2]
            cropped_images = []
            for i in range(2):
                cropped_images.append(crop_img[int(i*(h * 0.25)):int((i+3)*(h * 0.25)), 0:int(w)])
                cropped_mask = apply_mask(crop_norm[int(i*(h * 0.25)):int((i+3)*(h * 0.25)), 0:int(w)])
                if(average(cropped_mask) > 100):
                    #cv2.imshow("cropped", cropped_images[i])
                    passwords.append(password(cropped_images[i], model, processor))
                    #print(passwords)
                    #cv2.waitKey(0)

    translation_table = dict.fromkeys(map(ord, '.,'), None)
    passwords = [pas.translate(translation_table) for pas in passwords]
    passwords = [pas for pas in passwords if len(pas) >= 4 and pas.isalnum()]
    r = [x for x, _ in Counter(passwords).most_common(2)]
    print("final answers:", r)
    return r


def check_notes(directory_in_str):
    directory = os.fsencode(directory_in_str)
    results = {}
    for image_path in os.listdir(directory):
        filename = os.fsdecode(image_path)
        image_full_path = os.path.join(directory_in_str, filename)
        image = cv2.imread(image_full_path)
        if image is None:
            raise FileNotFoundError(f"Could not find image at {image_full_path}")
        found = has_note(image)
        results[filename] = found
        print(f"{filename}: {found}")
    return results


print("finished imports")
processor = TrOCRProcessor.from_pretrained(fr"/home/perry/code/stepper_file/nav_finale/local_processor")
model = VisionEncoderDecoderModel.from_pretrained(fr"C:/home/perry/code/stepper_file/nav_finale/local_model")
directory_in_str = fr"/home/perry/code/stepper_file/nav_finale/camera_pic"

capture_image()
check_notes(directory_in_str)
print(run_detection(directory_in_str, model, processor))

#for i in range(3):
    #os.remove(fr"/home/perry/code/stepper_file/nav_finale/camera_pic/" + str(i) + ".jpg")
