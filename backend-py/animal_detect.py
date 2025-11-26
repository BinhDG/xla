import torch
from torchvision import models, transforms
from PIL import Image
import os
import torch.nn.functional as F

# 1. Tải Model MobileNetV2
# Dùng pretrained=True (cách cũ nhưng ổn định hơn trên mọi version)
model = models.mobilenet_v2(weights=models.MobileNet_V2_Weights.IMAGENET1K_V1)
model.eval()

# 2. Định nghĩa bộ xử lý ảnh thủ công (CHUẨN CÔNG NGHIỆP)
# Đây là công thức bắt buộc cho các model ImageNet
preprocess = transforms.Compose([
    transforms.Resize(256),             # Bước 1: Phóng to ảnh lên 256
    transforms.CenterCrop(224),         # Bước 2: Cắt lấy tâm 224x224
    transforms.ToTensor(),              # Bước 3: Chuyển thành Tensor số thực (0-1)
    transforms.Normalize(               # Bước 4: Chuẩn hóa màu sắc (quan trọng nhất)
        mean=[0.485, 0.456, 0.406], 
        std=[0.229, 0.224, 0.225]
    )
])

# Tải danh sách tên class của ImageNet (1000 loài)
try:
    with open("imagenet_classes.txt", "r") as f:
        labels = [line.strip() for line in f.readlines()]
except:
    # Nếu chưa có file text thì dùng tạm danh sách online của PyTorch
    weights = models.MobileNet_V2_Weights.IMAGENET1K_V1
    labels = weights.meta["categories"]

def predict_animal(image_path):
    try:
        if not os.path.exists(image_path):
            return "Lỗi: Không tìm thấy ảnh"

        # B1: Đọc ảnh và chuyển sang RGB (đề phòng ảnh PNG có nền trong suốt gây lỗi)
        img = Image.open(image_path).convert('RGB')
        
        # B2: Xử lý ảnh qua bộ lọc
        input_tensor = preprocess(img)
        input_batch = input_tensor.unsqueeze(0) # Tạo batch size = 1

        # B3: Dự đoán
        with torch.no_grad():
            output = model(input_batch)
        
        # B4: Tính xác suất (Softmax)
        probabilities = torch.nn.functional.softmax(output[0], dim=0)
        
        # B5: Lấy Top 1
        top_prob, top_catid = torch.topk(probabilities, 1)
        
        confidence = round(top_prob.item() * 100, 2)
        class_id = top_catid.item()
        english_name = labels[class_id]

        # Dịch sang tiếng Việt
        vietnamese_name = translate_animal_name(english_name)

        # In debug ra terminal để kiểm tra
        print(f"DEBUG: ID={class_id} | Name={english_name} | Conf={confidence}%")

        return f"{vietnamese_name} ({confidence}%)"

    except Exception as e:
        print(f"Lỗi nhận diện: {e}")
        return "Không nhận diện được"

def translate_animal_name(english_name):
    # Hàm dịch tên
    english_name = english_name.lower().replace('_', ' ')
    
    dictionary = {
        'tench': 'Cá Tinca',
        'goldfish': 'Cá Vàng',
        'great white shark': 'Cá Mập Trắng',
        'tiger shark': 'Cá Mập Hổ',
        'hammerhead': 'Cá Mập Búa',
        'stingray': 'Cá Đuối',
        'hen': 'Gà Mái', 'rooster': 'Gà Trống', 'cock': 'Gà Trống',
        'ostrich': 'Đà Điểu',
        'brambling': 'Chim Sẻ', 'robin': 'Chim Cổ Đỏ',
        'bald eagle': 'Đại Bàng Đầu Trắng', 'vulture': 'Kền Kền',
        'owl': 'Con Cú',
        'lizard': 'Thằn Lằn', 'iguana': 'Kỳ Đà',
        'african chameleon': 'Tắc Kè Hoa',
        'komodo dragon': 'Rồng Komodo',
        'crocodile': 'Cá Sấu',
        'cobra': 'Rắn Hổ Mang', 'green mamba': 'Rắn Lục',
        'sea snake': 'Rắn Biển',
        'trilobite': 'Bọ Ba Thùy', 'scorpion': 'Bọ Cạp',
        'tarantula': 'Nhện Tarantula',
        'centipede': 'Rết',
        'macaw': 'Vẹt Đuôi Dài',
        'lorikeet': 'Vẹt Cầu Vồng',
        'koala': 'Gấu Túi Koala',
        'wombat': 'Gấu Túi Wombat',
        'jellyfish': 'Sứa',
        'snail': 'Ốc Sên',
        'lobster': 'Tôm Hùm',
        'crab': 'Con Cua',
        'chihuahua': 'Chó Chihuahua',
        'japanese spaniel': 'Chó Nhật',
        'maltese dog': 'Chó Maltese',
        'pekinese': 'Chó Bắc Kinh',
        'shih-tzu': 'Chó Shih Tzu',
        'basset': 'Chó Basset',
        'beagle': 'Chó Beagle',
        'doberman': 'Chó Doberman',
        'golden retriever': 'Chó Golden',
        'labrador retriever': 'Chó Labrador',
        'german shepherd': 'Chó Becgie',
        'rottweiler': 'Chó Rottweiler',
        'border collie': 'Chó Border Collie',
        'pug': 'Chó Pug',
        'tabby': 'Mèo Mướp',
        'tiger cat': 'Mèo Vằn',
        'persian cat': 'Mèo Ba Tư',
        'siamese cat': 'Mèo Xiêm',
        'egyptian cat': 'Mèo Ai Cập',
        'cougar': 'Báo Sư Tử',
        'lynx': 'Linh Miêu',
        'leopard': 'Báo Gấm',
        'snow leopard': 'Báo Tuyết',
        'jaguar': 'Báo Đốm',
        'lion': 'Sư Tử',
        'tiger': 'Con Hổ',
        'cheetah': 'Báo Săn',
        'brown bear': 'Gấu Nâu',
        'american black bear': 'Gấu Đen',
        'polar bear': 'Gấu Bắc Cực',
        'sloth bear': 'Gấu Lười',
        'mongoose': 'Cầy Mangut',
        'ladybug': 'Bọ Rùa',
        'fly': 'Con Ruồi',
        'bee': 'Con Ong',
        'ant': 'Con Kiến',
        'grasshopper': 'Châu Chấu',
        'cockroach': 'Gián',
        'mantis': 'Bọ Ngựa',
        'dragonfly': 'Chuồn Chuồn',
        'butterfly': 'Bướm',
        'starfish': 'Sao Biển',
        'hare': 'Thỏ Rừng',
        'hamster': 'Chuột Hamster',
        'porcupine': 'Nhím',
        'guinea pig': 'Chuột Lang',
        'zebra': 'Ngựa Vằn',
        'pig': 'Con Lợn',
        'hippopotamus': 'Hà Mã',
        'ox': 'Con Bò',
        'water buffalo': 'Trâu Nước',
        'bison': 'Bò Rừng',
        'ram': 'Cừu Đực',
        'impala': 'Linh Dương',
        'gazelle': 'Linh Dương Gazelle',
        'camel': 'Lạc Đà',
        'llama': 'Lạc Đà Không Bướu',
        'badger': 'Con Lửng',
        'orangutan': 'Đười Ươi',
        'gorilla': 'Khỉ Đột',
        'chimpanzee': 'Tinh Tinh',
        'gibbon': 'Vượn',
        'baboon': 'Khỉ Đầu Chó',
        'panda': 'Gấu Trúc',
        'eel': 'Lươn',
        'alpaca': 'Lạc Đà Alpaca',
        'rabbit': 'Con Thỏ',
        'bat': 'Con Dơi',
        'whale': 'Cá Voi',
        'dolphin': 'Cá Heo',
        'sheep': 'Con Cừu',
        'horse': 'Con Ngựa',
        'deer': 'Con Hươu',
        'bear': 'Con Gấu',
        'wolf': 'Chó Sói',
        'fox': 'Con Cáo',
        'monkey': 'Con Khỉ',
        'snake': 'Con Rắn',
        'mouse': 'Con Chuột',
        'goose': 'Con Ngỗng',
        'duck': 'Con Vịt',
        'goat': 'Con Dê',
        'cow': 'Con Bò',
        'cat': 'Con Mèo',
        'dog': 'Con Chó',
        'Macaque': 'Con Khỉ'
    }

    # Tìm chính xác trước
    if english_name in dictionary:
        return dictionary[english_name]

    # Tìm tương đối
    for key, value in dictionary.items():
        if key in english_name:
            return value
            
    return english_name.title()