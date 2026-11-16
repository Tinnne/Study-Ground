import time

import torch
import wandb
from torch import nn, optim

# --- Tip: Uncomment the line below if you want to test without logging in ---
# os.environ["WANDB_MODE"] = "offline"

# 1. Define hyperparameters
config = {
    "learning_rate": 0.005,
    "epochs": 25,
    "batch_size": 256,
    "hidden_dim": 1024,
    "architecture": "SimpleMLP",
    "dataset": "Synthetic-Classification",
}

# 2. Initialize the W&B run
run = wandb.init(
    project="wsl-gpu-test",
    name="pytorch-mockup-run",
    config=config,
)

# 3. Setup device & verify GPU
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"\n[INFO] Running on: {device}")
if torch.cuda.is_available():
    print(f"[INFO] GPU Name: {torch.cuda.get_device_name(0)}\n")

# 4. Generate dummy synthetic data on the GPU
# (Using moderately large tensors to register memory and compute in W&B)
num_samples = 40_000
num_features = 256

X = torch.randn(num_samples, num_features, device=device)
y = torch.randint(0, 2, (num_samples,), device=device)

dataset = torch.utils.data.TensorDataset(X, y)
loader = torch.utils.data.DataLoader(
    dataset, batch_size=config["batch_size"], shuffle=True
)

# 5. Define a small neural network
model = nn.Sequential(
    nn.Linear(num_features, config["hidden_dim"]),
    nn.ReLU(),
    nn.Linear(config["hidden_dim"], config["hidden_dim"]),
    nn.ReLU(),
    nn.Linear(config["hidden_dim"], 2),
).to(device)

criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=config["learning_rate"])

# 6. Training loop simulation
print("Starting training...")
for epoch in range(config["epochs"]):
    model.train()
    total_loss = 0.0
    correct = 0
    total = 0

    for batch_x, batch_y in loader:
        optimizer.zero_grad()
        outputs = model(batch_x)
        loss = criterion(outputs, batch_y)
        loss.backward()
        optimizer.step()

        total_loss += loss.item() * batch_x.size(0)
        preds = outputs.argmax(dim=1)
        correct += (preds == batch_y).sum().item()
        total += batch_y.size(0)

    epoch_loss = total_loss / total
    epoch_acc = correct / total

    # Log metrics to W&B
    wandb.log(
        {
            "epoch": epoch + 1,
            "train/loss": epoch_loss,
            "train/accuracy": epoch_acc,
        }
    )

    print(
        f"Epoch [{epoch + 1:02d}/{config['epochs']}] -> Loss: {epoch_loss:.4f} | Accuracy: {epoch_acc * 100:.2f}%"
    )

    # Small pause per epoch so you can see the graphs stream in real time
    time.sleep(0.4)

# 7. Finalize the run
wandb.finish()
print("\n[SUCCESS] Run complete! Click the link printed above to view your run.")
