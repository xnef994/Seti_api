def process_message(content: str):
    clean_content = content.strip()
    length_word = len(clean_content)
    word_count = len(clean_content.split())
    metadata = {"length_word": length_word, "word_count": word_count}
    return clean_content, metadata
