import pickle


def load_object(file_path):
    with open(file_path, "rb") as f:
        return pickle.load(f)
