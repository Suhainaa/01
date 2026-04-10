from .extensions import db
from .models import CodingPlatform, MCQPlatform, CompanyPrep, PracticeQuestion


def add_if_not_exists(model, unique_field, value, **kwargs):
    existing = model.query.filter(getattr(model, unique_field) == value).first()
    if not existing:
        obj = model(**kwargs)
        db.session.add(obj)


def add_question_if_not_exists(question_type, language, question, options=None, correct_answer="", explanation="", difficulty="Medium"):
    existing = PracticeQuestion.query.filter_by(
        question_type=question_type,
        language=language,
        question=question
    ).first()

    if not existing:
        db.session.add(
            PracticeQuestion(
                question_type=question_type,
                language=language,
                question=question,
                options=options,
                correct_answer=correct_answer,
                explanation=explanation,
                difficulty=difficulty
            )
        )


def seed_platforms():
    coding_platforms = [
        ("LeetCode", "https://leetcode.com/", "DSA and interview coding practice"),
        ("HackerRank", "https://www.hackerrank.com/", "Coding, SQL, interview kit"),
        ("CodeChef", "https://www.codechef.com/", "Competitive programming"),
        ("GeeksforGeeks Practice", "https://practice.geeksforgeeks.org/", "Coding and DSA"),
        ("Codeforces", "https://codeforces.com/", "Contest-based coding"),
        ("AtCoder", "https://atcoder.jp/", "Algorithm contests"),
        ("InterviewBit", "https://www.interviewbit.com/", "Interview preparation"),
        ("Exercism", "https://exercism.org/", "Practice by language"),
        ("TopCoder", "https://www.topcoder.com/", "Competitive programming"),
        ("Coding Ninjas CodeStudio", "https://www.codingninjas.com/studio", "Structured coding practice"),
        ("HackerEarth", "https://www.hackerearth.com/", "Coding and hiring challenges"),
        ("SPOJ", "https://www.spoj.com/", "Algorithmic problems"),
        ("Coderbyte", "https://coderbyte.com/", "Coding interview prep"),
        ("Codewars", "https://www.codewars.com/", "Skill-based coding challenges"),
        ("Project Euler", "https://projecteuler.net/", "Mathematical programming"),
        ("Replit 100 Days of Code", "https://replit.com/learn", "Daily coding learning"),
        ("BinarySearch", "https://binarysearch.com/", "Interview-oriented coding"),
        ("Edabit", "https://edabit.com/", "Beginner-friendly coding"),
        ("Programiz Challenges", "https://www.programiz.com/python-programming/online-compiler", "Language practice"),
        ("AlgoExpert", "https://www.algoexpert.io/", "Interview coding practice")
    ]

    for name, url, desc in coding_platforms:
        add_if_not_exists(
            CodingPlatform,
            "name",
            name,
            name=name,
            url=url,
            description=desc
        )

    mcq_platforms = [
        ("IndiaBIX", "https://www.indiabix.com/", "Aptitude and technical MCQs"),
        ("GeeksforGeeks Quiz", "https://www.geeksforgeeks.org/quizzes/", "Technical quizzes"),
        ("TutorialsPoint", "https://www.tutorialspoint.com/online_quiz.htm", "Programming and tech quizzes"),
        ("Sanfoundry", "https://www.sanfoundry.com/", "Engineering MCQs"),
        ("Javatpoint Quiz", "https://www.javatpoint.com/quiz", "Programming MCQs"),
        ("ProProfs", "https://www.proprofs.com/quiz-school/", "General and technical quizzes"),
        ("Freshersworld", "https://placement.freshersworld.com/placement-papers", "Placement preparation"),
        ("Examveda", "https://www.examveda.com/", "Technical MCQs"),
        ("Studytonight MCQ", "https://www.studytonight.com/mcq", "CS fundamentals MCQ"),
        ("W3Schools Quiz", "https://www.w3schools.com/quiztest/", "Web tech quizzes"),
        ("PrepInsta", "https://prepinsta.com/", "Placement prep and MCQ"),
        ("FacePrep", "https://www.faceprep.in/", "Placement practice"),
        ("CareerRide", "https://www.careerride.com/online-practice-tests.aspx", "Aptitude and technical tests"),
        ("JavaTpoint Aptitude", "https://www.javatpoint.com/aptitude-questions", "Aptitude questions"),
        ("Simplilearn SkillUp", "https://www.simplilearn.com/skillup-free-online-courses", "Free learning and assessment"),
        ("Khan Academy Computing", "https://www.khanacademy.org/computing", "Foundation learning"),
        ("ClassMarker Demo Tests", "https://www.classmarker.com/online-test/create/", "Mock quiz style"),
        ("MeritTrac", "https://www.merittrac.com/", "Assessment-based prep"),
        ("Testbook", "https://testbook.com/", "Aptitude and reasoning practice"),
        ("Pocket Aptitude", "https://www.pocketaptitude.com/", "Aptitude practice")
    ]

    for name, url, desc in mcq_platforms:
        add_if_not_exists(
            MCQPlatform,
            "name",
            name,
            name=name,
            url=url,
            description=desc
        )

    companies = [
        {
            "company_name": "Wipro",
            "rounds": "Aptitude Test, Coding Test, Essay/Written Communication, Technical Interview, HR Interview",
            "common_questions": "OOPs, DBMS, CN, coding basics, puzzles, self-introduction, project explanation",
            "preparation_tips": "Practice aptitude daily, revise core CS, prepare project explanation, improve communication and confidence"
        },
        {
            "company_name": "TCS",
            "rounds": "TCS NQT, Coding/Aptitude, Technical Interview, Managerial/HR Round",
            "common_questions": "Arrays, strings, SQL, OOPs, CN, OS, resume questions, situational HR",
            "preparation_tips": "Focus on NQT pattern, communication, coding basics, and mock interviews"
        },
        {
            "company_name": "Accenture",
            "rounds": "Cognitive Assessment, Technical Assessment, Coding, Communication Assessment, Interview",
            "common_questions": "Pseudocode, SQL, OOPs, Java/Python, project-based questions, strengths/weaknesses",
            "preparation_tips": "Improve aptitude speed, coding logic, spoken English, and role-specific project discussion"
        },
        {
            "company_name": "Cognizant",
            "rounds": "Online Test, Coding, Technical Interview, HR Round",
            "common_questions": "Programming basics, DBMS, DSA, project questions, scenario-based HR questions",
            "preparation_tips": "Revise fundamentals, solve easy-medium coding questions, learn resume storytelling"
        },
        {
            "company_name": "Hexaware",
            "rounds": "Aptitude, Technical Test, Coding, Technical Interview, HR Interview",
            "common_questions": "Java/Python/C basics, SQL, OOPs, projects, strengths, adaptability, teamwork",
            "preparation_tips": "Prepare coding and aptitude, revise resume, be ready with domain knowledge and examples"
        }
    ]

    for c in companies:
        add_if_not_exists(
            CompanyPrep,
            "company_name",
            c["company_name"],
            **c
        )

    mcq_bank = {
        "python": [
            ("What is the output type of len([1,2,3])?", "int|str|list|float", "int", "len returns integer length.", "Easy"),
            ("Which keyword is used to define a function in Python?", "func|define|def|function", "def", "Python uses def.", "Easy"),
            ("Which data structure uses key-value pairs?", "list|tuple|dictionary|set", "dictionary", "Dictionary stores key-value pairs.", "Easy"),
            ("Which symbol is used for comments in Python?", "//|#|/*|--", "#", "Python comments use #.", "Easy"),
            ("Which method adds an item to a list?", "append()|add()|insertItem()|push()", "append()", "append adds item to list.", "Easy"),
            ("Which keyword is used for exception handling?", "catch|error|try|exceptonly", "try", "Python uses try-except.", "Easy"),
            ("Which operator is used for exponent?", "^|**|//|%%", "**", "Exponent operator is **.", "Easy"),
            ("What is the output of type({})?", "list|tuple|dict|set", "dict", "Empty braces create dict.", "Easy"),
            ("Which loop is used to iterate over a sequence?", "repeat|for|foreachonly|do", "for", "for loop iterates over sequence.", "Easy"),
            ("What does range(5) return count?", "4|5|6|depends", "5", "range(5) gives 5 values.", "Easy"),
            ("Which keyword creates a class?", "object|class|struct|define", "class", "class creates class.", "Easy"),
            ("Which function takes input from user?", "scan()|input()|read()|get()", "input()", "input reads user input.", "Easy"),
            ("Which of these is mutable?", "tuple|string|list|int", "list", "List is mutable.", "Medium"),
            ("Which method removes spaces from both ends?", "trim()|strip()|remove()|clean()", "strip()", "strip removes spaces.", "Easy"),
            ("Which keyword is used to import modules?", "include|using|import|require", "import", "Python uses import.", "Easy"),
            ("What is the index of first element in list?", "1|-1|0|depends", "0", "Python starts index at 0.", "Easy"),
            ("Which of these creates a tuple?", "[1,2]|{1,2}|(1,2)|<1,2>", "(1,2)", "Parentheses create tuple.", "Easy"),
            ("What does // mean in Python?", "division|floor division|comment|power", "floor division", "Double slash is floor division.", "Easy"),
            ("Which built-in function sorts a list and returns a new list?", "sort()|sorted()|order()|arrange()", "sorted()", "sorted returns new list.", "Medium"),
            ("Which keyword skips current iteration?", "stop|skip|continue|pass", "continue", "continue skips iteration.", "Easy"),
            ("Which keyword exits loop?", "break|exit|stop|return", "break", "break exits loop.", "Easy"),
            ("Which type stores unique values?", "list|tuple|set|dict", "set", "Set stores unique values.", "Easy"),
            ("Which function gives absolute value?", "mod()|abs()|absolute()|fabsonly", "abs()", "abs gives absolute value.", "Easy"),
            ("What is correct file open mode for reading?", "r|w|a|x", "r", "r is read mode.", "Easy"),
            ("Which method converts string to lowercase?", "lower()|small()|down()|case()", "lower()", "lower converts lowercase.", "Easy"),
            ("Which statement is used for anonymous functions?", "lambda|inline|defanon|func", "lambda", "lambda creates anonymous function.", "Medium"),
            ("Which library is commonly used for arrays in Python?", "pandas|numpy|matplotlib|tkinter", "numpy", "NumPy handles arrays.", "Medium"),
            ("Which method returns dictionary keys?", "keys()|getkeys()|items()|values()", "keys()", "keys returns dict keys.", "Easy"),
            ("What is the result of 10 % 3?", "1|2|3|0", "1", "Modulo gives remainder.", "Easy"),
            ("Which statement does nothing and acts as placeholder?", "skip|pass|hold|none", "pass", "pass is placeholder.", "Easy")
        ],
        "java": [
            ("Which keyword is used for inheritance in Java?", "extends|implements|inherit|super", "extends", "Class inheritance uses extends.", "Easy"),
            ("Java is a ___ language.", "compiled only|interpreted only|both compiled and interpreted|none", "both compiled and interpreted", "Compiled to bytecode and run on JVM.", "Medium"),
            ("Which method is the entry point of Java program?", "start()|main()|run()|init()", "main()", "Execution starts from main.", "Easy"),
            ("Which keyword creates object?", "new|create|class|make", "new", "new creates object.", "Easy"),
            ("Which package is automatically imported?", "java.util|java.lang|java.io|java.net", "java.lang", "java.lang is default import.", "Easy"),
            ("Which data type stores whole numbers?", "float|double|int|char", "int", "int stores integers.", "Easy"),
            ("Which symbol is used to end a statement?", ".|:|;|,", ";", "Semicolon ends statement.", "Easy"),
            ("Which keyword is used to define class?", "object|class|struct|define", "class", "class defines a class.", "Easy"),
            ("Which keyword prevents inheritance?", "static|final|private|const", "final", "final class cannot be inherited.", "Medium"),
            ("Which loop checks condition after execution?", "for|while|do while|foreach", "do while", "do while runs once before check.", "Easy"),
            ("Which keyword is used to inherit interface?", "extends|implements|interface|uses", "implements", "Classes implement interfaces.", "Easy"),
            ("Which data type stores true or false?", "bit|boolean|bool|logical", "boolean", "boolean stores true/false.", "Easy"),
            ("Which operator compares values?", "=|==|===|!=", "==", "== compares values.", "Easy"),
            ("Which method prints text with newline?", "print()|echo()|System.out.println()|println()", "System.out.println()", "Standard output method.", "Easy"),
            ("Which collection allows duplicates?", "Set|Map|List|None", "List", "List allows duplicates.", "Easy"),
            ("Which exception occurs when dividing by zero?", "IOException|ArithmeticException|NullPointerException|ClassNotFoundException", "ArithmeticException", "Division by zero causes ArithmeticException.", "Medium"),
            ("Which keyword refers current object?", "super|self|this|current", "this", "this refers current object.", "Easy"),
            ("Which keyword refers parent class?", "base|parent|super|this", "super", "super refers parent class.", "Easy"),
            ("Which concept allows many forms?", "Abstraction|Inheritance|Polymorphism|Encapsulation", "Polymorphism", "Many forms means polymorphism.", "Medium"),
            ("Which access modifier is most restrictive?", "public|private|protected|default", "private", "private is most restrictive.", "Easy"),
            ("Which method is used to convert string to integer?", "Integer.parseInt()|toInt()|intValue()|parse()", "Integer.parseInt()", "Used for string to int conversion.", "Easy"),
            ("Which one is not primitive type?", "int|char|String|double", "String", "String is a class.", "Easy"),
            ("Array index starts from?", "1|0|-1|depends", "0", "Java indexing starts at 0.", "Easy"),
            ("Which keyword handles exceptions?", "catch|try|except|error", "try", "try-catch handles exceptions.", "Easy"),
            ("Which keyword is used to stop loop?", "stop|exit|break|return", "break", "break exits loop.", "Easy"),
            ("Which keyword skips current iteration?", "pass|skip|continue|goto", "continue", "continue skips iteration.", "Easy"),
            ("Which class is used for input from keyboard?", "Scanner|Reader|Buffer|Input", "Scanner", "Scanner takes input.", "Easy"),
            ("Which package contains Scanner?", "java.io|java.util|java.lang|java.net", "java.util", "Scanner is in java.util.", "Easy"),
            ("Which method gets length of string?", "length|size()|length()|count()", "length()", "String length() method.", "Easy"),
            ("Which keyword is used to define constant variable?", "fixed|const|final|static", "final", "final makes variable constant.", "Easy")
        ],
        "c": [
            ("Which header file is used for printf()?", "stdio.h|string.h|math.h|conio.h", "stdio.h", "printf belongs to stdio.h.", "Easy"),
            ("Which symbol is used to access value through pointer?", "*|&|%|#", "*", "Pointer dereference uses *.", "Easy"),
            ("Which loop is guaranteed to execute at least once?", "for|while|do while|none", "do while", "do while executes body before checking.", "Easy"),
            ("Which function reads formatted input?", "scanf()|input()|read()|gets()", "scanf()", "scanf reads formatted input.", "Easy"),
            ("Which symbol gets address of variable?", "*|&|#|@", "&", "Address-of operator is &.", "Easy"),
            ("Which data type stores single character?", "string|char|character|byte", "char", "char stores one character.", "Easy"),
            ("Which function is used to find string length?", "strcount()|strlen()|length()|size()", "strlen()", "strlen returns string length.", "Easy"),
            ("Which header is used for string functions?", "stdio.h|string.h|ctype.h|math.h", "string.h", "String functions are in string.h.", "Easy"),
            ("Which keyword is used for decision making?", "check|if|switchonly|when", "if", "if handles condition.", "Easy"),
            ("Which operator is modulus?", "/|%|*|//", "%", "Modulo gives remainder.", "Easy"),
            ("Array indexing starts from?", "1|0|-1|depends", "0", "C arrays start from 0.", "Easy"),
            ("Which keyword defines constant?", "fixed|const|static|final", "const", "const creates constant.", "Easy"),
            ("Which loop is best when iterations known?", "while|do while|for|switch", "for", "for loop used when count known.", "Easy"),
            ("Which function exits from a loop early?", "stop|return|break|skip", "break", "break exits loop.", "Easy"),
            ("Which keyword skips current iteration?", "continue|skip|pass|next", "continue", "continue skips current iteration.", "Easy"),
            ("Which function compares two strings?", "strcmp()|compare()|strcompare()|cmp()", "strcmp()", "strcmp compares strings.", "Medium"),
            ("Which function copies string?", "strcopy()|strcpy()|copystr()|cpy()", "strcpy()", "strcpy copies strings.", "Easy"),
            ("Which header is used for malloc()?", "stdlib.h|malloc.h only|stdio.h|string.h", "stdlib.h", "malloc is declared in stdlib.h.", "Medium"),
            ("What is size of char in C?", "1 byte|2 bytes|4 bytes|depends always 8", "1 byte", "char is 1 byte.", "Easy"),
            ("Which function allocates dynamic memory?", "alloc()|malloc()|new()|create()", "malloc()", "malloc allocates memory.", "Easy"),
            ("Which function frees dynamic memory?", "remove()|delete()|free()|clear()", "free()", "free deallocates memory.", "Easy"),
            ("Which symbol ends a statement?", ".|;|:|,", ";", "Semicolon ends statement.", "Easy"),
            ("Which function prints a string line?", "printf()|puts()|show()|display()", "puts()", "puts prints string.", "Easy"),
            ("Which operator increments value by 1?", "++|+1|+=|--", "++", "Increment operator is ++.", "Easy"),
            ("Which operator decrements value by 1?", "--|-1|-=|++", "--", "Decrement operator is --.", "Easy"),
            ("Which storage class retains value between function calls?", "auto|register|static|extern", "static", "static retains value.", "Medium"),
            ("Which keyword declares external variable?", "outer|extern|global|external", "extern", "extern used for external declaration.", "Medium"),
            ("Which function returns to caller from function?", "stop|break|return|exit", "return", "return exits function.", "Easy"),
            ("Which statement is used for multiple choices?", "if|switch|for|goto", "switch", "switch handles multiple choices.", "Easy"),
            ("Which token begins block in C?", "{|(|[|<", "{", "Curly brace starts block.", "Easy")
        ]
    }

    coding_bank = {
        "python": [
            ("Write a program to reverse a string.", "Easy"),
            ("Write a program to find factorial of a number.", "Easy"),
            ("Write a program to check whether a number is palindrome.", "Easy"),
            ("Write a program to count vowels in a string.", "Easy"),
            ("Write a program to find sum of digits of a number.", "Easy"),
            ("Write a program to sort a list in ascending order.", "Medium"),
            ("Write a program to remove duplicates from a list.", "Medium"),
            ("Write a program to find second largest number in a list.", "Medium"),
            ("Write a program to check whether two strings are anagrams.", "Medium"),
            ("Write a program to print Fibonacci series up to n terms.", "Medium"),
            ("Write a program to implement binary search.", "Hard"),
            ("Write a program to find longest substring without repeating characters.", "Hard"),
            ("Write a program to rotate a list by k positions.", "Hard"),
            ("Write a program to merge two sorted lists.", "Hard")
        ],
        "java": [
            ("Write a program to find whether a number is prime.", "Easy"),
            ("Write a program to find largest element in an array.", "Easy"),
            ("Write a program to swap two numbers.", "Easy"),
            ("Write a program to check even or odd.", "Easy"),
            ("Write a program to reverse a number.", "Easy"),
            ("Write a program to sort an array in ascending order.", "Medium"),
            ("Write a program to count frequency of each character in a string.", "Medium"),
            ("Write a program to remove duplicates from an array.", "Medium"),
            ("Write a program to check palindrome string.", "Medium"),
            ("Write a program to print multiplication table.", "Medium"),
            ("Write a program to implement binary search.", "Hard"),
            ("Write a program to find missing number in an array.", "Hard"),
            ("Write a program to merge two arrays.", "Hard"),
            ("Write a program to find duplicate elements in array.", "Hard")
        ],
        "c": [
            ("Write a program to find factorial of a number.", "Easy"),
            ("Write a program to swap two numbers.", "Easy"),
            ("Write a program to check whether a number is even or odd.", "Easy"),
            ("Write a program to reverse a number.", "Easy"),
            ("Write a program to find sum of array elements.", "Easy"),
            ("Write a program to sort an array.", "Medium"),
            ("Write a program to count vowels in a string.", "Medium"),
            ("Write a program to find maximum and minimum in array.", "Medium"),
            ("Write a program to check palindrome string.", "Medium"),
            ("Write a program to implement matrix addition.", "Medium"),
            ("Write a program to implement binary search.", "Hard"),
            ("Write a program to merge two arrays.", "Hard"),
            ("Write a program to remove duplicate elements from array.", "Hard"),
            ("Write a program to find second largest element in array.", "Hard")
        ]
    }

    hr_bank = {
        "python": [
            "Tell me about yourself.",
            "Why do you want this role?",
            "What are your strengths and weaknesses?",
            "Explain one project you are proud of.",
            "Why should we hire you?",
            "Where do you see yourself in 5 years?",
            "How do you handle pressure and deadlines?",
            "Describe a challenge you faced and how you solved it.",
            "Are you a team player? Give an example.",
            "What do you know about our company?",
            "Why did you choose your degree?",
            "What motivates you to learn technology?",
            "How do you prioritize tasks?",
            "Tell me about a time you made a mistake.",
            "How do you handle criticism?"
        ],
        "java": [
            "Tell me about yourself.",
            "Why do you want to become a software developer?",
            "Explain one project you are proud of.",
            "What are your career goals?",
            "What are your strengths and weaknesses?",
            "How do you work in a team?",
            "Describe a deadline you successfully handled.",
            "Why should we hire you?",
            "What do you know about this role?",
            "How do you learn new technologies?",
            "Tell me about a leadership experience.",
            "How do you solve conflicts in a team?",
            "What motivates you?",
            "Tell me about a difficult bug you solved.",
            "How do you prepare for interviews?"
        ],
        "c": [
            "Tell me about yourself.",
            "Why are you interested in this company?",
            "Why should we hire you?",
            "What are your strengths?",
            "What is your biggest weakness?",
            "Describe a challenge you overcame.",
            "Are you comfortable working under pressure?",
            "How do you handle teamwork?",
            "What are your long-term goals?",
            "How do you improve your communication skills?",
            "What is your proudest academic achievement?",
            "How do you manage time?",
            "Tell me about your project experience.",
            "How do you react to failure?",
            "What makes you suitable for this role?"
        ]
    }

    for lang, items in mcq_bank.items():
        for q, opts, ans, exp, diff in items:
            add_question_if_not_exists(
                question_type="mcq",
                language=lang,
                question=q,
                options=opts,
                correct_answer=ans,
                explanation=exp,
                difficulty=diff
            )

    for lang, items in coding_bank.items():
        for q, diff in items:
            add_question_if_not_exists(
                question_type="coding",
                language=lang,
                question=q,
                options=None,
                correct_answer="",
                explanation="Write a complete solution with correct logic, syntax, and edge-case handling.",
                difficulty=diff
            )

    for lang, items in hr_bank.items():
        for q in items:
            add_question_if_not_exists(
                question_type="hr",
                language=lang,
                question=q,
                options=None,
                correct_answer="",
                explanation="Answer with confidence, structure, examples, and clarity.",
                difficulty="Medium"
            )

    db.session.commit()