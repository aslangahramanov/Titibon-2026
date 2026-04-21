ascii_chars = {
    "ə" : "e",
    "ı" : "i",
    "ü" : "u",
    "ö" : "o",
    "ş" : "sh",
    "ğ" : "g",
    "ç" : "ch",
    "@" : "-",
    "!" : "-",
    "/" : "-",
}



def sluggenerator(title):
    result = ''
    for char in title:
        if ascii_chars.get(char):
            result += ascii_chars.get(char)
            continue
        result += char
    result = result.lower().replace(" ", "-")
    return result
