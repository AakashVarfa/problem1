# caption.py

import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)


# Image preprocessing
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


# CNN Encoder using ResNet50
class EncoderCNN(nn.Module):

    def __init__(self):
        super().__init__()

        resnet = models.resnet50(
            weights=models.ResNet50_Weights.DEFAULT
        )

        self.features = nn.Sequential(
            *list(resnet.children())[:-1]
        )

        for param in self.features.parameters():
            param.requires_grad = False

    def forward(self, images):
        features = self.features(images)
        return features.flatten(1)


# LSTM Decoder
class DecoderLSTM(nn.Module):

    def __init__(self, embed_size, hidden_size,
                 vocab_size):

        super().__init__()

        self.embed = nn.Embedding(
            vocab_size, embed_size
        )

        self.linear = nn.Linear(2048, embed_size)

        self.lstm = nn.LSTM(
            embed_size,
            hidden_size,
            batch_first=True
        )

        self.fc = nn.Linear(hidden_size, vocab_size)

    def forward(self, features, captions):

        features = self.linear(features).unsqueeze(1)
        embeddings = self.embed(captions)

        inputs = torch.cat(
            (features, embeddings), dim=1
        )

        outputs, _ = self.lstm(inputs)

        return self.fc(outputs)


# Image caption generation
def generate_caption(image_path, encoder,
                     decoder, word_map,
                     max_length=30):

    encoder.eval()
    decoder.eval()

    image = Image.open(image_path).convert("RGB")
    image = transform(image).unsqueeze(0).to(device)

    idx_to_word = {
        index: word
        for word, index in word_map.items()
    }

    caption = []

    with torch.no_grad():

        features = encoder(image)
        inputs = decoder.linear(features).unsqueeze(1)

        hidden = None

        for _ in range(max_length):

            outputs, hidden = decoder.lstm(inputs, hidden)

            prediction = decoder.fc(outputs[:, -1, :])
            predicted_id = prediction.argmax(dim=1).item()

            word = idx_to_word.get(predicted_id, "<unk>")

            if word == "<end>":
                break

            if word != "<start>":
                caption.append(word)

            next_word = torch.tensor(
                [[predicted_id]], device=device
            )

            inputs = decoder.embed(next_word)

    return " ".join(caption)


# Main program
if __name__ == "__main__":

    checkpoint = torch.load(
        "caption_model.pth",
        map_location=device,
        weights_only=True
    )

    word_map = checkpoint["word_map"]

    encoder = EncoderCNN().to(device)

    decoder = DecoderLSTM(
        checkpoint["embed_size"],
        checkpoint["hidden_size"],
        len(word_map)
    ).to(device)

    decoder.load_state_dict(
        checkpoint["decoder_state_dict"]
    )

    image_path = input("Enter image path: ")

    caption = generate_caption(
        image_path, encoder, decoder, word_map
    )

    print("\nGenerated Caption:", caption)

    image = Image.open(image_path)
    image.show()