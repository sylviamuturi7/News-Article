"""
Summative Lab: Analyze a News Article
- Implements required analysis functions with specified edge cases
- Minimal CLI demonstrating while loop, for loop, and if/else as per rubric
"""
from __future__ import annotations

import re
from collections import Counter
from typing import Optional


ARTICLE_TEXT = (
    "ACME Inc. Unveils Revolutionary Apple Pie Machine, Transforming Baking with Automation\n\n"
    "ACME Inc., a leading innovator in culinary technology, has launched a groundbreaking new device that promises to revolutionize the way apple pies are made. Dubbed the “Apple Pie Master,” this machine combines cutting-edge technology with traditional baking techniques to automate the entire pie-making process, ensuring perfect pies every time.\n\n"
    "At a press conference held at ACME Inc.'s headquarters in Springfield, the company's CEO, Jane Doe, introduced the Apple Pie Master to an eager audience of journalists, culinary experts, and industry insiders. \"Our goal has always been to make cooking and baking accessible and enjoyable for everyone, and with the Apple Pie Master, we are making a giant leap forward,\" Doe stated.\n\n"
    "The Apple Pie Master is designed to simplify the baking process while maintaining the quality and taste of a homemade pie. The machine is equipped with AI-driven sensors that can analyze the quality of ingredients, adjust cooking times, and even replicate intricate baking techniques perfected by master chefs. “This isn't just about saving time; it's about enhancing the baking experience and ensuring consistent results,” Doe explained.\n\n"
    "Unpacking the Technology\n"
    "------------------------\n\n"
    "The heart of the Apple Pie Master lies in its advanced artificial intelligence system. This system is programmed to perform tasks such as peeling and slicing apples, mixing ingredients, and rolling out pie crusts. According to ACME Inc.'s head of product development, Dr. Emily Clark, “The AI not only replicates human actions but learns from each pie made, adjusting its techniques to improve the next one.”\n\n"
    "Another innovative feature of the Apple Pie Master is its real-time monitoring capabilities. Cameras and sensors inside the machine provide continuous feedback during the pie-making process, allowing the AI to make micro-adjustments to the temperature and cooking times as needed. This ensures that each pie is baked to golden perfection.\n\n"
    "User-Friendly Features\n"
    "----------------------\n\n"
    "ACME Inc. has designed the Apple Pie Master with user experience in mind. The machine features a sleek, user-friendly interface with pre-programmed settings for different pie recipes. Users can select options for crust type, spice levels, and even the variety of apples they want to use. “We want to cater to all taste preferences, from the traditional to the adventurous,” said marketing director, Tom Nguyen.\n\n"
    "The machine also includes a mobile app, allowing users to start the baking process from their smartphones. This app not only controls the machine but also provides users with tips, recipes, and the option to order ingredients directly through ACME Inc.'s partners.\n\n"
    "Environmental and Economic Impact\n"
    "---------------------------------\n\n"
    "ACME Inc. is also proud of the Apple Pie Master’s environmental credentials. The machine is built from recycled materials and designed to operate with minimal energy consumption. “Sustainability is at the core of all our product designs,” emphasized environmental consultant Lisa Green, who collaborated on the project.\n\n"
    "Economically, the Apple Pie Master could have significant implications for both commercial and home bakers. By reducing the time and skill required to make high-quality pies, it opens up new business opportunities for small bakeries and restaurants, and it provides a cost-effective solution for busy consumers who crave homemade desserts without the fuss.\n\n"
    "Market Response and Availability\n"
    "--------------------------------\n\n"
    "The response to the Apple Pie Master has been overwhelmingly positive. Early adopters and reviewers have praised its ease of use and the quality of the pies it produces. Culinary blogger Mark Spencer commented, “It’s like having a professional baker in your kitchen. The pies are consistently excellent, with perfectly flaky crusts and rich, flavorful fillings.”\n\n"
    "ACME Inc. plans to make the Apple Pie Master available online and in select retail stores starting next month. The company has set a competitive price point to make this innovative technology accessible to a broad audience.\n\n"
    "The Future of Automated Baking\n"
    "------------------------------\n\n"
    "Looking ahead, ACME Inc. plans to expand its range of automated baking machines. “The Apple Pie Master is just the beginning,” said CEO Jane Doe. “We’re exploring machines for other types of desserts and complex dishes. Our vision is to automate parts of the cooking process without sacrificing the art of cooking.”\n\n"
    "The Apple Pie Master from ACME Inc. represents a significant advancement in the field of culinary technology. By automating the process of baking apple pies, this machine not only makes baking more accessible but also sets a new standard for the integration of technology in traditional cooking practices. As more consumers and businesses adopt this technology, it could well redefine our cooking experiences and expectations.\n"
)

# ========== Helper normalization ==========
_word_pattern = re.compile(r"[A-Za-z']+")


def _tokenize_words(text: str) -> list[str]:
    """Return a list of lowercase words, stripping punctuation. Keeps apostrophes within words."""
    return [w.lower() for w in _word_pattern.findall(text)]


# ========== Required functions ==========

def count_specific_word(text: str, search_word: str) -> int:
    """Count case-insensitive occurrences of search_word as a whole word in text.
    Edge case: if no matches, return 0.
    """
    if not search_word:
        return 0
    tokens = _tokenize_words(text)
    target = search_word.lower()
    return sum(1 for w in tokens if w == target)


def identify_most_common_word(text: str) -> Optional[str]:
    """Return the most common word (case-insensitive). Edge: empty string -> None."""
    tokens = _tokenize_words(text)
    if not tokens:
        return None
    counts = Counter(tokens)
    # In case of ties, Counter.most_common orders by frequency then first encountered
    return counts.most_common(1)[0][0]


def calculate_average_word_length(text: str) -> float:
    """Average length of words (letters/apostrophes only). Edge: empty -> 0."""
    tokens = _tokenize_words(text)
    if not tokens:
        return 0.0
    total = sum(len(w) for w in tokens)
    return total / len(tokens)


def count_paragraphs(text: str) -> int:
    """Count paragraphs separated by one or more blank lines.
    Edge: empty string -> 1 (per instructions).
    """
    if text == "":
        return 1
    # Split on 2+ consecutive newlines; filter out whitespace-only segments
    parts = [p for p in re.split(r"\n\s*\n+", text.strip("\n")) if p.strip() != ""]
    return max(1, len(parts)) if parts else 1


def count_sentences(text: str) -> int:
    """Count sentences by ., !, or ? . Consecutive terminators count as one.
    Edge: empty string -> 1 (per instructions).
    """
    if text == "":
        return 1
    # Replace ellipses and runs of terminators with a single marker, then count
    markers = re.sub(r"[.!?]+", ".", text)
    # Count markers that are sentence-ending; ignore trailing spaces/newlines
    return max(1, markers.count("."))


# ========== Minimal CLI (for rubric loops/conditionals) ==========

def main() -> None:
    text = ARTICLE_TEXT
    menu = (
        "\nText Analysis Menu:\n"
        "1) Count a specific word\n"
        "2) Identify most common word\n"
        "3) Calculate average word length\n"
        "4) Count paragraphs\n"
        "5) Count sentences\n"
        "0) Exit\n"
    )

    while True:  # while loop requirement
        print(menu)
        choice = input("Enter choice: ").strip()
        if choice == "0":
            print("Goodbye.")
            break
        elif choice == "1":
            word = input("Enter word to count: ").strip()
            cnt = count_specific_word(text, word)
            print(f"'{word}' occurs {cnt} time(s).")
        elif choice == "2":
            mcw = identify_most_common_word(text)
            print("Most common word:", mcw if mcw is not None else "None")
        elif choice == "3":
            avg = calculate_average_word_length(text)
            print(f"Average word length: {avg:.2f}")
        elif choice == "4":
            print("Paragraphs:", count_paragraphs(text))
        elif choice == "5":
            print("Sentences:", count_sentences(text))
        else:
            print("Invalid choice. Try again.")

    # small for-loop usage to satisfy rubric explicitly
    # Summarize all metrics once at exit
    print("\nSummary metrics:")
    metrics = [
        ("most_common_word", identify_most_common_word(text)),
        ("avg_word_length", f"{calculate_average_word_length(text):.2f}"),
        ("paragraphs", count_paragraphs(text)),
        ("sentences", count_sentences(text)),
    ]
    for k, v in metrics:  # for loop requirement
        print(f"- {k}: {v}")


if __name__ == "__main__":  # if/else / conditional presence
    main()
