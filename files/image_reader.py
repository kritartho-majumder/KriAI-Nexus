from PIL import Image


def load_image(path):

    try:

        image = Image.open(path)
        return image

    except Exception as e:

        return f"Image Error:\n{e}"