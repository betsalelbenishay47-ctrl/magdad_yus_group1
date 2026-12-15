
from transformers import TrOCRProcessor, VisionEncoderDecoderModel


processor = TrOCRProcessor.from_pretrained("microsoft/trocr-base-handwritten")
model = VisionEncoderDecoderModel.from_pretrained("microsoft/trocr-base-handwritten")

processor.save_pretrained(fr"C:\Users\TLP\-\magdad_yus_group1\sagi's part\local_processor")

model.save_pretrained(fr"C:\Users\TLP\-\magdad_yus_group1\sagi's part\local_model")

