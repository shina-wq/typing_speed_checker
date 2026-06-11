import random

PARAGRAPHS = [
    "The art of typing quickly and accurately is a skill that takes time and patience to develop. Many professional typists spend years honing their craft, focusing not just on speed but on precision. The best typists know that accuracy always comes before speed, because fixing mistakes costs more time than slowing down in the first place.",

    "Python is one of the most popular programming languages in the world today. It is known for its clean syntax and readability, making it an excellent choice for beginners and experienced developers alike. From web development to data science, machine learning to automation, Python has proven itself as a versatile and powerful tool in nearly every field of software engineering.",

    "The human brain is a remarkable organ capable of processing enormous amounts of information every second. Scientists have spent decades trying to understand how memory, attention, and perception work together to create our experience of the world. Despite major advances in neuroscience, much of what the brain does remains a fascinating and deeply complex mystery.",

    "Space exploration has always captured the imagination of people around the world. From the first moon landing in 1969 to the ongoing missions to Mars, humanity has consistently pushed the boundaries of what is possible. The desire to explore the unknown is deeply wired into our nature, driving us to build faster rockets, smarter rovers, and bolder dreams for the future.",

    "Reading books is one of the most valuable habits a person can develop. Books expose us to new ideas, different perspectives, and worlds we would never otherwise encounter. Whether you prefer fiction or nonfiction, thrillers or philosophy, the act of reading exercises the mind and builds empathy in ways that few other activities can match.",
]

def get_random_paragraph():
    return random.choice(PARAGRAPHS)