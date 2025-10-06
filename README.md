# CIFAR-10 Image Classification

PyTorchを使った画像分類Webアプリケーション

## 技術スタック

- Python 3.11 + FastAPI
- PyTorch + TorchVision
- React 18 + TypeScript
- Docker Compose

## 起動方法

```bash
docker-compose up --build
```

アクセス先:
- Frontend: http://localhost:4000
- Backend API: http://localhost:8001
- API Docs: http://localhost:8001/docs

## API エンドポイント

### 画像分類
```bash
curl -X POST -F "file=@image.jpg" http://localhost:8001/predict
```

レスポンス例:
```json
{
  "label": "airplane",
  "score": 0.85,
  "all_predictions": [
    {"label": "airplane", "score": 0.85},
    {"label": "ship", "score": 0.12},
    {"label": "bird", "score": 0.03}
  ]
}
```

## CIFAR-10 分類カテゴリ

airplane, automobile, bird, cat, deer, dog, frog, horse, ship, truck

## プロジェクト構成

```
play-deep-learning/
├── docker-compose.yml
├── backend/
│   ├── main.py
│   ├── model/
│   │   └── cifar10_model.py
│   ├── utils/
│   │   └── image_processing.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── App.tsx
│   │   └── components/
│   ├── package.json
│   └── Dockerfile
└── README.md
```

## 開発時のコマンド

```bash
# バックエンド単体起動
cd backend && python main.py

# フロントエンド単体起動
cd frontend && npm start

# ログ確認
docker-compose logs -f backend
docker-compose logs -f frontend

# コンテナ停止
docker-compose down
```