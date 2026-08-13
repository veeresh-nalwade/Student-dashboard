from .dataset import generate_dataset
from .train import train_model


def run_pipeline():
    generate_dataset()
    train_model()


if __name__ == "__main__":
    run_pipeline()
