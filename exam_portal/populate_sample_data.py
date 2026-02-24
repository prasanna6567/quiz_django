"""
Sample Data Population Script
Run this script to populate the database with sample questions and exams

Usage:
    python populate_sample_data.py

This will create:
- 2 Subjects (Mathematics, Science)
- 6 Topics
- 20 Sample Questions
- 1 Sample Exam
"""

import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'exam_portal.settings')
django.setup()

from exam_app.models import Subject, Topic, Question, Exam
from exam_app.views import generate_exam_code

def populate_sample_data():
    print("Starting sample data population...")
    
    # Create Subjects
    print("\n1. Creating Subjects...")
    subjects = {}
    subject_names = ["Mathematics", "Science", "English", "History", "Programming"]
    
    for name in subject_names:
        subject, _ = Subject.objects.get_or_create(name=name)
        subjects[name] = subject
        print(f"   ✓ Created/Retrieved: {name}")
    
    math_subject = subjects["Mathematics"]
    science_subject = subjects["Science"]
    english_subject = subjects["English"]
    history_subject = subjects["History"]
    programming_subject = subjects["Programming"]
    
    # Create Topics
    print("\n2. Creating Topics...")
    topics = [
        (math_subject, "Algebra"),
        (math_subject, "Geometry"),
        (math_subject, "Calculus"),
        (science_subject, "Physics"),
        (science_subject, "Chemistry"),
        (science_subject, "Biology"),
        (english_subject, "Grammar"),
        (english_subject, "Literature"),
        (history_subject, "World History"),
        (history_subject, "Modern History"),
        (programming_subject, "Python"),
        (programming_subject, "JavaScript"),
    ]
    
    topic_objects = {}
    for subject, topic_name in topics:
        topic, _ = Topic.objects.get_or_create(subject=subject, name=topic_name)
        topic_objects[(subject.id, topic_name)] = topic
        print(f"   ✓ Created/Retrieved: {subject.name} - {topic_name}")
    
    # Create Sample Questions for Mathematics - Algebra
    print("\n3. Creating Sample Questions for Mathematics - Algebra...")
    algebra_questions = [
        # Easy
        {"q": "What is the solution to 2x + 5 = 13?", "opt": ["2", "4", "6", "8"], "ans": 2, "lvl": "easy"},
        {"q": "Solve: x + 7 = 15", "opt": ["6", "8", "10", "12"], "ans": 1, "lvl": "easy"},
        {"q": "What is 3x = 21? Find x", "opt": ["5", "7", "9", "11"], "ans": 2, "lvl": "easy"},
        {"q": "Simplify: 2x + 3x - x", "opt": ["3x", "4x", "5x", "6x"], "ans": 3, "lvl": "easy"},
        {"q": "Factorize: x² + 7x + 12", "opt": ["(x+3)(x+4)", "(x+2)(x+6)", "(x+1)(x+12)", "(x+5)(x+2)"], "ans": 1, "lvl": "easy"},
        # Medium
        {"q": "Solve: x² - 5x + 6 = 0. What are the values of x?", "opt": ["1, 2", "2, 3", "3, 4", "4, 5"], "ans": 2, "lvl": "medium"},
        {"q": "If f(x) = 2x² + 3x - 5, find f(2)", "opt": ["3", "5", "9", "13"], "ans": 3, "lvl": "medium"},
        {"q": "Expand: (x + 2)(x + 3)", "opt": ["x² + 5x + 6", "x² + 6x + 5", "x² + 4x + 6", "x² + 5x + 5"], "ans": 1, "lvl": "medium"},
        {"q": "Solve: 2x² - 8x + 6 = 0", "opt": ["1, 2", "1, 3", "2, 3", "2, 4"], "ans": 2, "lvl": "medium"},
        # Hard
        {"q": "What is the quadratic formula?", "opt": ["x = -b/2a", "x = (-b ± √(b²-4ac))/2a", "x = b²-4ac", "x = a+b+c"], "ans": 2, "lvl": "hard"},
        {"q": "Find the sum of roots: x² - 7x + 12 = 0", "opt": ["7", "-7", "12", "-12"], "ans": 1, "lvl": "hard"},
    ]
    
    algebra_topic = topic_objects[(math_subject.id, "Algebra")]
    for q in algebra_questions:
        question, created = Question.objects.get_or_create(
            subject=math_subject,
            topic=algebra_topic,
            level=q["lvl"],
            question_text=q["q"],
            defaults={
                "option1": q["opt"][0],
                "option2": q["opt"][1],
                "option3": q["opt"][2],
                "option4": q["opt"][3],
                "correct_option": q["ans"]
            }
        )
        if created:
            print(f"   ✓ Created: {q['q'][:50]}...")
        else:
            print(f"   ℹ Already exists")
    
    # Create Sample Questions for Mathematics - Geometry
    print("\n3.5 Creating Sample Questions for Mathematics - Geometry...")
    geometry_questions = [
        # Easy
        {"q": "What is the sum of angles in a triangle?", "opt": ["90°", "180°", "270°", "360°"], "ans": 2, "lvl": "easy"},
        {"q": "How many sides does a hexagon have?", "opt": ["4", "5", "6", "7"], "ans": 3, "lvl": "easy"},
        {"q": "What is the formula for the area of a circle?", "opt": ["πr", "2πr", "πr²", "πr³"], "ans": 3, "lvl": "easy"},
        {"q": "A right angle measures:", "opt": ["45°", "60°", "90°", "120°"], "ans": 3, "lvl": "easy"},
        # Medium
        {"q": "What is the Pythagorean theorem?", "opt": ["a+b=c", "a²+b²=c²", "a×b=c", "a/b=c"], "ans": 2, "lvl": "medium"},
        {"q": "The area of a rectangle is length × width. If L=8 and W=5, area=?", "opt": ["13", "26", "40", "45"], "ans": 3, "lvl": "medium"},
        # Hard
        {"q": "What is the volume of a sphere with radius r?", "opt": ["4/3 πr³", "4πr³", "πr³", "2πr³"], "ans": 1, "lvl": "hard"},
    ]
    
    geometry_topic = topic_objects[(math_subject.id, "Geometry")]
    for q in geometry_questions:
        question, created = Question.objects.get_or_create(
            subject=math_subject,
            topic=geometry_topic,
            level=q["lvl"],
            question_text=q["q"],
            defaults={
                "option1": q["opt"][0],
                "option2": q["opt"][1],
                "option3": q["opt"][2],
                "option4": q["opt"][3],
                "correct_option": q["ans"]
            }
        )
        if created:
            print(f"   ✓ Created: {q['q'][:50]}...")
        else:
            print(f"   ℹ Already exists")
    
    # Create Sample Questions for Mathematics - Calculus
    print("\n3.6 Creating Sample Questions for Mathematics - Calculus...")
    calculus_questions = [
        # Easy
        {"q": "The derivative of x² is:", "opt": ["x", "2x", "x³", "2"], "ans": 2, "lvl": "easy"},
        {"q": "The integral of a constant c is:", "opt": ["0", "c", "cx + C", "cx"], "ans": 3, "lvl": "easy"},
        # Medium
        {"q": "What is the derivative of sin(x)?", "opt": ["cos(x)", "-cos(x)", "sin(x)", "tan(x)"], "ans": 1, "lvl": "medium"},
        {"q": "The limit of (x²-1)/(x-1) as x→1 is:", "opt": ["0", "1", "2", "Undefined"], "ans": 3, "lvl": "medium"},
        # Hard
        {"q": "What is the second derivative of f(x) = x⁴?", "opt": ["4x³", "12x²", "4x⁴", "8x²"], "ans": 2, "lvl": "hard"},
    ]
    
    calculus_topic = topic_objects[(math_subject.id, "Calculus")]
    for q in calculus_questions:
        question, created = Question.objects.get_or_create(
            subject=math_subject,
            topic=calculus_topic,
            level=q["lvl"],
            question_text=q["q"],
            defaults={
                "option1": q["opt"][0],
                "option2": q["opt"][1],
                "option3": q["opt"][2],
                "option4": q["opt"][3],
                "correct_option": q["ans"]
            }
        )
        if created:
            print(f"   ✓ Created: {q['q'][:50]}...")
        else:
            print(f"   ℹ Already exists")

    # Create Sample Questions for Science - Physics
    print("\n4. Creating Sample Questions for Science - Physics...")
    physics_questions = [
        # Easy
        {"q": "What is the SI unit of Force?", "opt": ["Joule", "Newton", "Watt", "Pascal"], "ans": 2, "lvl": "easy"},
        {"q": "What is the formula for Kinetic Energy?", "opt": ["E = mgh", "E = ½mv²", "E = Fd", "E = mgh + ½mv²"], "ans": 2, "lvl": "easy"},
        {"q": "What is the speed of light in vacuum?", "opt": ["3 × 10⁸ m/s", "3 × 10⁹ m/s", "3 × 10⁷ m/s", "3 × 10⁶ m/s"], "ans": 1, "lvl": "easy"},
        {"q": "Newton's second law: F = ma. What does 'a' represent?", "opt": ["Area", "Acceleration", "Amplitude", "Angle"], "ans": 2, "lvl": "easy"},
        {"q": "Which term represents the rate of change of velocity?", "opt": ["Speed", "Distance", "Acceleration", "Displacement"], "ans": 3, "lvl": "easy"},
        # Medium
        {"q": "An object of mass 5 kg is pushed with a force of 20 N. What is its acceleration?", "opt": ["4 m/s²", "5 m/s²", "2 m/s²", "10 m/s²"], "ans": 1, "lvl": "medium"},
        {"q": "What is the relationship between distance and time in uniform motion?", "opt": ["Linear", "Quadratic", "Cubic", "Exponential"], "ans": 1, "lvl": "medium"},
        {"q": "A ball is thrown upward. At the highest point, its velocity is:", "opt": ["Maximum", "Zero", "Minimum", "Infinite"], "ans": 2, "lvl": "medium"},
        {"q": "What is the formula for momentum?", "opt": ["p = mv", "p = mgh", "p = ½mv²", "p = ma"], "ans": 1, "lvl": "medium"},
        # Hard
        {"q": "If an object falls for 4 seconds from rest, what is the distance covered? (g = 10 m/s²)", "opt": ["40 m", "60 m", "80 m", "160 m"], "ans": 3, "lvl": "hard"},
        {"q": "What is the work done by a 10 N force moving an object 5 m in the same direction?", "opt": ["15 J", "30 J", "50 J", "100 J"], "ans": 3, "lvl": "hard"},
    ]
    
    physics_topic = topic_objects[(science_subject.id, "Physics")]
    for q in physics_questions:
        question, created = Question.objects.get_or_create(
            subject=science_subject,
            topic=physics_topic,
            level=q["lvl"],
            question_text=q["q"],
            defaults={
                "option1": q["opt"][0],
                "option2": q["opt"][1],
                "option3": q["opt"][2],
                "option4": q["opt"][3],
                "correct_option": q["ans"]
            }
        )
        if created:
            print(f"   ✓ Created: {q['q'][:50]}...")
        else:
            print(f"   ℹ Already exists")
    
    # Create Sample Questions for Science - Chemistry
    print("\n5. Creating Sample Questions for Science - Chemistry...")
    chemistry_questions = [
        # Easy
        {"q": "What is the chemical symbol for Gold?", "opt": ["Gd", "Go", "Au", "Ag"], "ans": 3, "lvl": "easy"},
        {"q": "What is the atomic number of Carbon?", "opt": ["4", "6", "8", "12"], "ans": 2, "lvl": "easy"},
        {"q": "What is the pH value of neutral solution?", "opt": ["0", "7", "14", "1"], "ans": 2, "lvl": "easy"},
        {"q": "What is the chemical formula for table salt?", "opt": ["KCl", "NaCl", "CaCl₂", "MgCl₂"], "ans": 2, "lvl": "easy"},
        {"q": "How many valence electrons does Oxygen have?", "opt": ["2", "4", "6", "8"], "ans": 3, "lvl": "easy"},
        # Medium
        {"q": "What is the molecular weight of H₂O?", "opt": ["16 g/mol", "18 g/mol", "20 g/mol", "22 g/mol"], "ans": 2, "lvl": "medium"},
        {"q": "Which gas is produced when a metal reacts with acid?", "opt": ["Oxygen", "Hydrogen", "Nitrogen", "Chlorine"], "ans": 2, "lvl": "medium"},
        {"q": "What is the electronic configuration of Helium?", "opt": ["1s¹", "1s²", "2s²", "2p⁶"], "ans": 2, "lvl": "medium"},
        {"q": "Which type of bond is formed between H and Cl in HCl?", "opt": ["Ionic", "Covalent", "Metallic", "Hydrogen"], "ans": 2, "lvl": "medium"},
        # Hard
        {"q": "What is the oxidation state of Sulfur in H₂SO₄?", "opt": ["+2", "+4", "+6", "+8"], "ans": 3, "lvl": "hard"},
        {"q": "How many moles of O₂ are needed to burn 1 mole of CH₄?", "opt": ["1", "2", "3", "4"], "ans": 2, "lvl": "hard"},
    ]
    
    chemistry_topic = topic_objects[(science_subject.id, "Chemistry")]
    for q in chemistry_questions:
        question, created = Question.objects.get_or_create(
            subject=science_subject,
            topic=chemistry_topic,
            level=q["lvl"],
            question_text=q["q"],
            defaults={
                "option1": q["opt"][0],
                "option2": q["opt"][1],
                "option3": q["opt"][2],
                "option4": q["opt"][3],
                "correct_option": q["ans"]
            }
        )
        if created:
            print(f"   ✓ Created: {q['q'][:50]}...")
        else:
            print(f"   ℹ Already exists")
    
    # Create Sample Questions for Science - Biology
    print("\n6. Creating Sample Questions for Science - Biology...")
    biology_questions = [
        # Easy
        {"q": "What is the basic unit of life?", "opt": ["Atom", "Cell", "Tissue", "Organ"], "ans": 2, "lvl": "easy"},
        {"q": "Which organelle is responsible for energy production in a cell?", "opt": ["Ribosome", "Nucleus", "Mitochondria", "Chloroplast"], "ans": 3, "lvl": "easy"},
        {"q": "What is the scientific term for the process by which plants make food?", "opt": ["Respiration", "Photosynthesis", "Fermentation", "Digestion"], "ans": 2, "lvl": "easy"},
        {"q": "What blood type is called the universal donor?", "opt": ["O+", "O-", "AB+", "AB-"], "ans": 2, "lvl": "easy"},
        {"q": "How many chambers does a human heart have?", "opt": ["2", "3", "4", "5"], "ans": 3, "lvl": "easy"},
        # Medium
        {"q": "What is the function of stomata in leaves?", "opt": ["Photosynthesis", "Gas exchange", "Nutrient absorption", "Water storage"], "ans": 2, "lvl": "medium"},
        {"q": "Which hormone is responsible for regulating blood glucose levels?", "opt": ["Thyroid", "Insulin", "Cortisol", "Adrenaline"], "ans": 2, "lvl": "medium"},
        {"q": "What percentage of the human body is water?", "opt": ["40%", "60%", "80%", "90%"], "ans": 2, "lvl": "medium"},
        {"q": "What is the main component of the cell membrane?", "opt": ["Protein", "Nucleotide", "Phospholipid", "Carbohydrate"], "ans": 3, "lvl": "medium"},
        # Hard
        {"q": "What is the process by which cells divide to form gametes?", "opt": ["Mitosis", "Meiosis", "Amitosis", "Binary fission"], "ans": 2, "lvl": "hard"},
        {"q": "In photosynthesis, which light-dependent reaction produces ATP and NADPH?", "opt": ["Calvin cycle", "Light reactions", "Krebs cycle", "Electron transport"], "ans": 2, "lvl": "hard"},
    ]
    
    biology_topic = topic_objects[(science_subject.id, "Biology")]
    for q in biology_questions:
        question, created = Question.objects.get_or_create(
            subject=science_subject,
            topic=biology_topic,
            level=q["lvl"],
            question_text=q["q"],
            defaults={
                "option1": q["opt"][0],
                "option2": q["opt"][1],
                "option3": q["opt"][2],
                "option4": q["opt"][3],
                "correct_option": q["ans"]
            }
        )
        if created:
            print(f"   ✓ Created: {q['q'][:50]}...")
        else:
            print(f"   ℹ Already exists")
    
    # Create Sample Questions for English - Grammar
    print("\n7. Creating Sample Questions for English - Grammar...")
    english_grammar_questions = [
        # Easy
        {"q": "Identify the noun in: 'The cat is sleeping'", "opt": ["The", "cat", "is", "sleeping"], "ans": 2, "lvl": "easy"},
        {"q": "Which is a pronoun: I, run, happy, or slowly?", "opt": ["run", "I", "happy", "slowly"], "ans": 2, "lvl": "easy"},
        {"q": "Complete: 'She ___ to school every day.'", "opt": ["go", "goes", "gone", "going"], "ans": 2, "lvl": "easy"},
        {"q": "What is the plural of 'child'?", "opt": ["childs", "childes", "children", "childer"], "ans": 3, "lvl": "easy"},
        # Medium
        {"q": "Identify the tense: 'I have been studying'", "opt": ["Simple present", "Present perfect continuous", "Past perfect", "Future continuous"], "ans": 2, "lvl": "medium"},
        {"q": "Which sentence is correct?", "opt": ["He don't like pizza", "He doesn't like pizza", "He not like pizza", "He dislike pizza"], "ans": 2, "lvl": "medium"},
        {"q": "What is the antonym of 'happy'?", "opt": ["Happily", "Happiness", "Unhappy", "Happiest"], "ans": 3, "lvl": "medium"},
        # Hard
        {"q": "Which sentence has correct subject-verb agreement?", "opt": ["The team are winning", "The team is winning", "The teams are wins", "The teams winning"], "ans": 2, "lvl": "hard"},
        {"q": "Identify the type of clause: 'Because it was raining'", "opt": ["Independent", "Dependent", "Coordinate", "Correlative"], "ans": 2, "lvl": "hard"},
    ]
    
    english_grammar_topic = topic_objects[(subjects["English"].id, "Grammar")]
    for q in english_grammar_questions:
        question, created = Question.objects.get_or_create(
            subject=subjects["English"],
            topic=english_grammar_topic,
            level=q["lvl"],
            question_text=q["q"],
            defaults={
                "option1": q["opt"][0],
                "option2": q["opt"][1],
                "option3": q["opt"][2],
                "option4": q["opt"][3],
                "correct_option": q["ans"]
            }
        )
        if created:
            print(f"   ✓ Created: {q['q'][:50]}...")
        else:
            print(f"   ℹ Already exists")
    
    # Create Sample Questions for English - Literature
    print("\n8. Creating Sample Questions for English - Literature...")
    english_literature_questions = [
        # Easy
        {"q": "Who wrote 'Romeo and Juliet'?", "opt": ["Jane Austen", "William Shakespeare", "Charles Dickens", "Mark Twain"], "ans": 2, "lvl": "easy"},
        {"q": "What is the main theme of 'Pride and Prejudice'?", "opt": ["War", "Love and marriage", "Adventure", "Mystery"], "ans": 2, "lvl": "easy"},
        {"q": "In 'The Great Gatsby', the green light symbolizes:", "opt": ["Money", "Hope and aspiration", "Jealousy", "Death"], "ans": 2, "lvl": "easy"},
        # Medium
        {"q": "What literary device is 'The moon smiled at us'?", "opt": ["Simile", "Metaphor", "Personification", "Alliteration"], "ans": 3, "lvl": "medium"},
        {"q": "Who is the author of '1984'?", "opt": ["George Orwell", "Aldous Huxley", "Ray Bradbury", "Philip K. Dick"], "ans": 1, "lvl": "medium"},
        # Hard
        {"q": "What is the narrative perspective of 'The Catcher in the Rye'?", "opt": ["Third person", "First person", "Second person", "Omniscient"], "ans": 2, "lvl": "hard"},
    ]
    
    english_literature_topic = topic_objects[(subjects["English"].id, "Literature")]
    for q in english_literature_questions:
        question, created = Question.objects.get_or_create(
            subject=subjects["English"],
            topic=english_literature_topic,
            level=q["lvl"],
            question_text=q["q"],
            defaults={
                "option1": q["opt"][0],
                "option2": q["opt"][1],
                "option3": q["opt"][2],
                "option4": q["opt"][3],
                "correct_option": q["ans"]
            }
        )
        if created:
            print(f"   ✓ Created: {q['q'][:50]}...")
        else:
            print(f"   ℹ Already exists")
    
    # Create Sample Questions for History - World History
    print("\n9. Creating Sample Questions for History - World History...")
    history_world_questions = [
        # Easy
        {"q": "In which year did World War II end?", "opt": ["1943", "1944", "1945", "1946"], "ans": 3, "lvl": "easy"},
        {"q": "Who was the first President of the United States?", "opt": ["Thomas Jefferson", "George Washington", "John Adams", "Benjamin Franklin"], "ans": 2, "lvl": "easy"},
        {"q": "The Renaissance originated in which country?", "opt": ["France", "Italy", "Spain", "Germany"], "ans": 2, "lvl": "easy"},
        # Medium
        {"q": "Which empire built the Great Wall of China?", "opt": ["Han", "Qin", "Ming", "Sui"], "ans": 3, "lvl": "medium"},
        {"q": "In what year did Columbus reach America?", "opt": ["1490", "1491", "1492", "1493"], "ans": 3, "lvl": "medium"},
        # Hard
        {"q": "What was the primary cause of the French Revolution?", "opt": ["Foreign invasion", "Economic crisis", "Religious conflict", "Military coup"], "ans": 2, "lvl": "hard"},
    ]
    
    history_world_topic = topic_objects[(subjects["History"].id, "World History")]
    for q in history_world_questions:
        question, created = Question.objects.get_or_create(
            subject=subjects["History"],
            topic=history_world_topic,
            level=q["lvl"],
            question_text=q["q"],
            defaults={
                "option1": q["opt"][0],
                "option2": q["opt"][1],
                "option3": q["opt"][2],
                "option4": q["opt"][3],
                "correct_option": q["ans"]
            }
        )
        if created:
            print(f"   ✓ Created: {q['q'][:50]}...")
        else:
            print(f"   ℹ Already exists")
    
    # Create Sample Questions for History - Modern History
    print("\n9.5 Creating Sample Questions for History - Modern History...")
    history_modern_questions = [
        # Easy
        {"q": "In which year did India gain independence?", "opt": ["1945", "1947", "1950", "1952"], "ans": 2, "lvl": "easy"},
        {"q": "Who was the first Prime Minister of India?", "opt": ["B.R. Ambedkar", "Jawaharlal Nehru", "Mahendra Gandhi", "Sardar Patel"], "ans": 2, "lvl": "easy"},
        # Medium
        {"q": "The Cold War was between which two powers?", "opt": ["US and Japan", "USSR and USA", "UK and France", "Germany and Italy"], "ans": 2, "lvl": "medium"},
        {"q": "When did the Berlin Wall fall?", "opt": ["1987", "1988", "1989", "1990"], "ans": 3, "lvl": "medium"},
        # Hard
        {"q": "What was the primary cause of the Vietnam War?", "opt": ["Economic", "Religious", "Ideological", "Territorial"], "ans": 3, "lvl": "hard"},
    ]
    
    history_modern_topic = topic_objects[(subjects["History"].id, "Modern History")]
    for q in history_modern_questions:
        question, created = Question.objects.get_or_create(
            subject=subjects["History"],
            topic=history_modern_topic,
            level=q["lvl"],
            question_text=q["q"],
            defaults={
                "option1": q["opt"][0],
                "option2": q["opt"][1],
                "option3": q["opt"][2],
                "option4": q["opt"][3],
                "correct_option": q["ans"]
            }
        )
        if created:
            print(f"   ✓ Created: {q['q'][:50]}...")
        else:
            print(f"   ℹ Already exists")

    # Create Sample Programming - JavaScript
    print("\n10.5 Creating Sample Questions for Programming - JavaScript...")
    javascript_questions = [
        # Easy
        {"q": "What method adds elements to the end of an array?", "opt": ["add()", "append()", "push()", "insert()"], "ans": 3, "lvl": "easy"},
        {"q": "Which keyword declares a variable in JavaScript?", "opt": ["var", "let", "const", "Both var and let"], "ans": 4, "lvl": "easy"},
        # Medium
        {"q": "What does 'setTimeout' do?", "opt": ["Loads page", "Delays execution", "Loop execution", "Catches errors"], "ans": 2, "lvl": "medium"},
        {"q": "How do you select an element by ID?", "opt": ["getElementByClass", "getElementById()", "querySelector()", "findElement()"], "ans": 2, "lvl": "medium"},
        # Hard
        {"q": "What is a callback function?", "opt": ["Function that calls itself", "Function passed as argument", "Async function", "Error handler"], "ans": 2, "lvl": "hard"},
    ]
    
    javascript_topic = topic_objects[(subjects["Programming"].id, "JavaScript")]
    for q in javascript_questions:
        question, created = Question.objects.get_or_create(
            subject=subjects["Programming"],
            topic=javascript_topic,
            level=q["lvl"],
            question_text=q["q"],
            defaults={
                "option1": q["opt"][0],
                "option2": q["opt"][1],
                "option3": q["opt"][2],
                "option4": q["opt"][3],
                "correct_option": q["ans"]
            }
        )
        if created:
            print(f"   ✓ Created: {q['q'][:50]}...")
        else:
            print(f"   ℹ Already exists")
    
    # Create Sample Questions for Programming - Python
    print("\n10. Creating Sample Questions for Programming - Python...")
    python_questions = [
        # Easy
        {"q": "What keyword is used to define a function in Python?", "opt": ["func", "function", "def", "define"], "ans": 3, "lvl": "easy"},
        {"q": "Which data structure is ordered and changeable?", "opt": ["Tuple", "List", "Set", "Dictionary"], "ans": 2, "lvl": "easy"},
        {"q": "What is the output of: print(5 + 3)?", "opt": ["53", "8", "5+3", "Error"], "ans": 2, "lvl": "easy"},
        {"q": "How do you create a comment in Python?", "opt": ["#", "//", "/**/", "--"], "ans": 1, "lvl": "easy"},
        # Medium
        {"q": "What does len() function return?", "opt": ["Length of string", "Number of list items", "Both", "Index position"], "ans": 3, "lvl": "medium"},
        {"q": "Which loop will iterate 5 times: for i in range(5)?", "opt": ["1-5", "0-4", "0-5", "1-4"], "ans": 2, "lvl": "medium"},
        # Hard
        {"q": "What is a lambda function in Python?", "opt": ["Large function", "Anonymous function", "Recursive function", "Built-in function"], "ans": 2, "lvl": "hard"},
    ]
    
    python_topic = topic_objects[(subjects["Programming"].id, "Python")]
    for q in python_questions:
        question, created = Question.objects.get_or_create(
            subject=subjects["Programming"],
            topic=python_topic,
            level=q["lvl"],
            question_text=q["q"],
            defaults={
                "option1": q["opt"][0],
                "option2": q["opt"][1],
                "option3": q["opt"][2],
                "option4": q["opt"][3],
                "correct_option": q["ans"]
            }
        )
        if created:
            print(f"   ✓ Created: {q['q'][:50]}...")
        else:
            print(f"   ℹ Already exists")
    
    # Create Sample Exam
    print("\n11. Creating Sample Exams...")
    algebra_topic = topic_objects[(math_subject.id, "Algebra")]
    exam1, created = Exam.objects.get_or_create(
        title="Algebra Basics Test",
        defaults={
            "subject": math_subject,
            "topic": algebra_topic,
            "level": "easy",
            "total_questions": 5,
            "duration_minutes": 10,
            "exam_code": generate_exam_code(),
            "is_active": True
        }
    )
    if created:
        print(f"   ✓ Created: {exam1.title}")
        print(f"   ✓ Exam Code: {exam1.exam_code}")
    else:
        print(f"   ℹ Already exists: {exam1.title}")
    
    physics_topic = topic_objects[(science_subject.id, "Physics")]
    exam2, created = Exam.objects.get_or_create(
        title="Physics Fundamentals",
        defaults={
            "subject": science_subject,
            "topic": physics_topic,
            "level": "easy",
            "total_questions": 5,
            "duration_minutes": 8,
            "exam_code": generate_exam_code(),
            "is_active": True
        }
    )
    if created:
        print(f"   ✓ Created: {exam2.title}")
        print(f"   ✓ Exam Code: {exam2.exam_code}")
    else:
        print(f"   ℹ Already exists: {exam2.title}")
    
    chemistry_topic = topic_objects[(science_subject.id, "Chemistry")]
    exam3, created = Exam.objects.get_or_create(
        title="Chemistry Test",
        defaults={
            "subject": science_subject,
            "topic": chemistry_topic,
            "level": "medium",
            "total_questions": 5,
            "duration_minutes": 10,
            "exam_code": generate_exam_code(),
            "is_active": True
        }
    )
    if created:
        print(f"   ✓ Created: {exam3.title}")
        print(f"   ✓ Exam Code: {exam3.exam_code}")
    else:
        print(f"   ℹ Already exists: {exam3.title}")
    
    biology_topic = topic_objects[(science_subject.id, "Biology")]
    exam4, created = Exam.objects.get_or_create(
        title="Biology Quiz",
        defaults={
            "subject": science_subject,
            "topic": biology_topic,
            "level": "easy",
            "total_questions": 5,
            "duration_minutes": 8,
            "exam_code": generate_exam_code(),
            "is_active": True
        }
    )
    if created:
        print(f"   ✓ Created: {exam4.title}")
        print(f"   ✓ Exam Code: {exam4.exam_code}")
    else:
        print(f"   ℹ Already exists: {exam4.title}")
    
    english_grammar_topic = topic_objects[(subjects["English"].id, "Grammar")]
    exam5, created = Exam.objects.get_or_create(
        title="English Grammar Test",
        defaults={
            "subject": subjects["English"],
            "topic": english_grammar_topic,
            "level": "medium",
            "total_questions": 5,
            "duration_minutes": 10,
            "exam_code": generate_exam_code(),
            "is_active": True
        }
    )
    if created:
        print(f"   ✓ Created: {exam5.title}")
        print(f"   ✓ Exam Code: {exam5.exam_code}")
    else:
        print(f"   ℹ Already exists: {exam5.title}")
    
    history_world_topic = topic_objects[(subjects["History"].id, "World History")]
    exam6, created = Exam.objects.get_or_create(
        title="World History Exam",
        defaults={
            "subject": subjects["History"],
            "topic": history_world_topic,
            "level": "easy",
            "total_questions": 5,
            "duration_minutes": 10,
            "exam_code": generate_exam_code(),
            "is_active": True
        }
    )
    if created:
        print(f"   ✓ Created: {exam6.title}")
        print(f"   ✓ Exam Code: {exam6.exam_code}")
    else:
        print(f"   ℹ Already exists: {exam6.title}")
    
    python_topic = topic_objects[(subjects["Programming"].id, "Python")]
    exam7, created = Exam.objects.get_or_create(
        title="Python Programming Test",
        defaults={
            "subject": subjects["Programming"],
            "topic": python_topic,
            "level": "medium",
            "total_questions": 5,
            "duration_minutes": 12,
            "exam_code": generate_exam_code(),
            "is_active": True
        }
    )
    if created:
        print(f"   ✓ Created: {exam7.title}")
        print(f"   ✓ Exam Code: {exam7.exam_code}")
    else:
        print(f"   ℹ Already exists: {exam7.title}")
    
    geometry_topic = topic_objects[(math_subject.id, "Geometry")]
    exam8, created = Exam.objects.get_or_create(
        title="Geometry Exam",
        defaults={
            "subject": math_subject,
            "topic": geometry_topic,
            "level": "medium",
            "total_questions": 5,
            "duration_minutes": 10,
            "exam_code": generate_exam_code(),
            "is_active": True
        }
    )
    if created:
        print(f"   ✓ Created: {exam8.title}")
        print(f"   ✓ Exam Code: {exam8.exam_code}")
    else:
        print(f"   ℹ Already exists: {exam8.title}")
    
    calculus_topic = topic_objects[(math_subject.id, "Calculus")]
    exam9, created = Exam.objects.get_or_create(
        title="Calculus Test",
        defaults={
            "subject": math_subject,
            "topic": calculus_topic,
            "level": "hard",
            "total_questions": 5,
            "duration_minutes": 15,
            "exam_code": generate_exam_code(),
            "is_active": True
        }
    )
    if created:
        print(f"   ✓ Created: {exam9.title}")
        print(f"   ✓ Exam Code: {exam9.exam_code}")
    else:
        print(f"   ℹ Already exists: {exam9.title}")
    
    history_modern_topic = topic_objects[(subjects["History"].id, "Modern History")]
    exam10, created = Exam.objects.get_or_create(
        title="Modern History Quiz",
        defaults={
            "subject": subjects["History"],
            "topic": history_modern_topic,
            "level": "medium",
            "total_questions": 5,
            "duration_minutes": 10,
            "exam_code": generate_exam_code(),
            "is_active": True
        }
    )
    if created:
        print(f"   ✓ Created: {exam10.title}")
        print(f"   ✓ Exam Code: {exam10.exam_code}")
    else:
        print(f"   ℹ Already exists: {exam10.title}")
    
    javascript_topic = topic_objects[(subjects["Programming"].id, "JavaScript")]
    exam11, created = Exam.objects.get_or_create(
        title="JavaScript Challenge",
        defaults={
            "subject": subjects["Programming"],
            "topic": javascript_topic,
            "level": "hard",
            "total_questions": 5,
            "duration_minutes": 12,
            "exam_code": generate_exam_code(),
            "is_active": True
        }
    )
    if created:
        print(f"   ✓ Created: {exam11.title}")
        print(f"   ✓ Exam Code: {exam11.exam_code}")
    else:
        print(f"   ℹ Already exists: {exam11.title}")
    
    english_literature_topic = topic_objects[(subjects["English"].id, "Literature")]
    exam12, created = Exam.objects.get_or_create(
        title="English Literature Test",
        defaults={
            "subject": subjects["English"],
            "topic": english_literature_topic,
            "level": "medium",
            "total_questions": 5,
            "duration_minutes": 10,
            "exam_code": generate_exam_code(),
            "is_active": True
        }
    )
    if created:
        print(f"   ✓ Created: {exam12.title}")
        print(f"   ✓ Exam Code: {exam12.exam_code}")
    else:
        print(f"   ℹ Already exists: {exam12.title}")
    
    print("\n" + "="*50)
    print("✅ Sample data population completed!")
    print("="*50)
    
    print("\nTotal counts:")
    print(f"  • Subjects: {Subject.objects.count()}")
    print(f"  • Topics: {Topic.objects.count()}")
    print(f"  • Questions: {Question.objects.count()}")
    print(f"  • Exams: {Exam.objects.count()}")
    
    print("\nExams created:")
    for exam in Exam.objects.all():
        print(f"  • {exam.title} (Code: {exam.exam_code})")
    
    print("\nYou can now:")
    print("  1. Login to admin panel: http://127.0.0.1:8000/admin/")
    print("  2. Create student accounts and take exams")
    print("  3. Share exam codes with students")

    # Create a default teacher (staff) account for convenience
    from django.contrib.auth.models import User
    teacher_username = 'teacher1'
    teacher_pw = 'teacherpass'
    if not User.objects.filter(username=teacher_username).exists():
        teacher = User.objects.create_user(username=teacher_username, password=teacher_pw, first_name='Teacher')
        teacher.is_staff = True
        teacher.save()
        print(f"\n✓ Created default teacher: {teacher_username} / {teacher_pw} (staff user)")
    else:
        print(f"\nℹ Default teacher '{teacher_username}' already exists.")


if __name__ == "__main__":
    try:
        populate_sample_data()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
