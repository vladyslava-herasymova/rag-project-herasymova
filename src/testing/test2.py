# Invariance testing
import sys  
from pathlib import Path  
sys.path.append(str(Path(__file__).parent.parent))

from search.pipeline import answer

invSets = [
    {
        "original": "Who won in 2010 Monaco Grand Prix? Answer with only the name.",
        "paraphrased": "Who came first during the 2010 Monaco Grand Prix? Answer with only the name.",
        "answer": "Mark Webber",
        "chunks": [2626, 2628]
    },
    {
        "original": "What is the formal name of the 2008 Hungarian Grand Prix? Answer with only the name.",
        "paraphrased": "How is the 2008 Hungarian Grand Prix formally called? Answer with only the name.",
        "answer": "Formula 1 ING Magyar Nagydij 2008",
        "chunks": [2307]
    },
    {
        "original": "Who took pole in 2022 British Grand Prix? Answer with only the name.",
        "paraphrased": "Which driver started from pole position during the 2022 British Grand Prix? Answer with only the name.",
        "answer": "Carlos Sainz",
        "chunks": [3776, 3777]
    },
]

dirExpSets = [
    [
        {
            "question": "Is ART Grand Prix a Spanish team? Answer Yes or No.",
            "answer": "No"
        },
        {
            "question": "Is ART Grand Prix a French team? Answer Yes or No.",
            "answer": "Yes"
        }
    ],
    [
        {
            "question": "Who won the 1952 Formula One season? Answer with only the name.",
            "answer": "Alberto Ascari"
        },
        {
            "question": "Who won the 1954 Formula One season? Answer with only the name.",
            "answer": "Juan Manuel Fangio"
        }
    ]
]


i = 0
for set in invSets:
    i += 1
    invSet1Ans1, invSet1AnsIsSure1, invSet1AnsIds1 = answer(set["original"])
    invSet1Ans2, invSet1AnsIsSure2, invSet1AnsIds2 = answer(set["paraphrased"])
    print(f"\n\nSet{i} results:")

    print(f"\nResult for original: {invSet1Ans1}")
    print(f"Result for paraphrased: {invSet1Ans2}")
    print(f"Correct answer: {set['answer']}")
    print(f"Results are identical: {invSet1Ans1 == invSet1Ans2}")
    print(f"Results are correct: {invSet1Ans1 == invSet1Ans2 == set['answer']}")

    correctChunks1 = 0
    correctChunks2 = 0
    interceptingChunks = 0
    for ch in invSet1AnsIds1:
        if ch in set["chunks"]:
            correctChunks1 += 1
        if ch in invSet1AnsIds2:
            interceptingChunks += 1

    for ch in invSet1AnsIds2:
        if ch in set["chunks"]:
            correctChunks2 += 1

    print(f"\nCorrect chunks for original: {correctChunks1} / {len(set['chunks'])} ({invSet1AnsIds1})")
    print(f"Correct chunks for paraphrased: {correctChunks2} / {len(set['chunks'])} ({invSet1AnsIds2})")
    print(f"Chunk interseption: {interceptingChunks} / 5")

i = 0
for set in dirExpSets:
    i += 1
    invSet1Ans1, invSet1AnsIsSure1, invSet1AnsIds1 = answer(set[0]["question"])
    invSet1Ans2, invSet1AnsIsSure2, invSet1AnsIds2 = answer(set[1]["question"])

    print(f"\n\nSet{i} results:")
    print(f"\nResult for original: {invSet1Ans1}")
    print(f"Correct answer for original: {set[0]['answer']}")
    print(f"Result is correct: {invSet1Ans1 == set[0]['answer']}")
    print(f"Result for changed: {invSet1Ans2}")
    print(f"Correct answer for changed: {set[1]['answer']}")
    print(f"Result is correct: {invSet1Ans2 == set[1]['answer']}")