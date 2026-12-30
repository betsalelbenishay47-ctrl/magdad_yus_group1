
from transformers import TrOCRProcessor, VisionEncoderDecoderModel


processor = TrOCRProcessor.from_pretrained("microsoft/trocr-base-handwritten")
model = VisionEncoderDecoderModel.from_pretrained("microsoft/trocr-base-handwritten")

processor.save_pretrained(fr"/home/perry/code/stepper_file/nav_finale/local_processor")

model.save_pretrained(fr"C:/home/perry/code/stepper_file/nav_finale/local_model")

