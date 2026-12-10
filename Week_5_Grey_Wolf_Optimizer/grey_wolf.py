import numpy as np
from PIL import Image
def create_sample_image():
    image = np.zeros((96, 96), dtype=np.uint8)
    image[:, :32] = 45
    image[:, 32:64] = 125
    image[:, 64:] = 210
    noise = np.random.normal(0, 12, image.shape)
    return np.clip(image.astype(float) + noise, 0, 255).astype(np.uint8)
def gwo_thresholding(image, n_wolves=25, iterations=80, seed=15):
    np.random.seed(seed)
    histogram = np.bincount(image.ravel(), minlength=256).astype(float)
    probability = histogram / histogram.sum()
    levels = np.arange(256)
    global_mean = np.sum(levels * probability)
    def between_class_variance(position):
        t1, t2 = sorted(
            np.clip(np.rint(position).astype(int), 1, 254)
        )
        if t1 == t2:
            return -1.0
        limits = [0, t1, t2, 256]
        variance = 0.0
        for low, high in zip(limits[:-1], limits[1:]):
            weight = probability[low:high].sum()
            if weight > 0:
                mean = (
                    np.sum(levels[low:high] * probability[low:high])
                    / weight
                )
                variance += weight * (mean - global_mean) ** 2
        return variance
    wolves = np.random.uniform(20, 235, (n_wolves, 2))
    alpha = beta = delta = None
    for iteration in range(iterations):
        scores = [between_class_variance(wolf) for wolf in wolves]
        order = np.argsort(scores)[::-1]
        alpha = wolves[order[0]].copy()
        beta = wolves[order[1]].copy()
        delta = wolves[order[2]].copy()
        a = 2 - 2 * iteration / iterations
        for i in range(n_wolves):
            candidate_positions = []
            for leader in (alpha, beta, delta):
                r1 = np.random.rand(2)
                r2 = np.random.rand(2)
                A = 2 * a * r1 - a
                C = 2 * r2
                distance = np.abs(C * leader - wolves[i])
                candidate_positions.append(leader - A * distance)
            wolves[i] = np.clip(
                np.mean(candidate_positions, axis=0), 1, 254
            )
    thresholds = sorted(np.rint(alpha).astype(int).tolist())
    segmented = np.digitize(image, thresholds).astype(np.uint8)
    return thresholds, between_class_variance(alpha), segmented
if __name__ == "__main__":
    np.random.seed(15)
    gray_image = create_sample_image()
    thresholds, score, segmented = gwo_thresholding(gray_image)
    Image.fromarray(gray_image).save("sample_grayscale.png")
    segmented_image = (segmented * 127).astype(np.uint8)
    Image.fromarray(segmented_image).save("segmented_output.png")
    print("Optimal thresholds:", thresholds)
    print("Between-class variance:", round(float(score), 4))
    print("Segmented regions:", int(segmented.max()) + 1)
