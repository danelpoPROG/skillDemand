import matplotlib.pyplot as plt


def draw_stats(offers, languages, title, image_path):
    if not len(offers):
        return None
    ordered_languages = sorted(languages, key=languages.get)
    amounts = []
    for language in ordered_languages:
        amounts.append((languages[language] * 100) / len(offers))
    bars = plt.barh(ordered_languages, amounts)
    plt.bar_label(bars, fmt="%.1f%%", padding=3)
    plt.xlim(0, 70)
    plt.title(title)
    plt.xlabel("% of offers")
    plt.tight_layout()
    plt.savefig(image_path)
    plt.close()
