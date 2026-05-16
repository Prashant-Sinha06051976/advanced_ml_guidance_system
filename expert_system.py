def generate_solution(category, question):

    data = {
        "Artificial Intelligence": {
            "solution": "Learn Python, NLP, Deep Learning, Transformers, and AI deployment using HuggingFace and OpenAI.",
            "references": [
                "https://huggingface.co/",
                "https://platform.openai.com/docs",
                "https://pytorch.org/",
                "https://www.tensorflow.org/"
            ],
            "tools": ["Python","PyTorch","TensorFlow","LangChain","OpenAI API"],
            "best_practices": [
                "Use clean datasets",
                "Train with evaluation metrics",
                "Use scalable architecture"
            ],
            "mistakes": [
                "Ignoring preprocessing",
                "Overfitting model",
                "No model monitoring"
            ]
        },

        "Web Development": {
            "solution": "Learn frontend and backend development using React, Flask, Node.js, and databases.",
            "references": [
                "https://react.dev/",
                "https://flask.palletsprojects.com/",
                "https://developer.mozilla.org/"
            ],
            "tools": ["React","Node.js","Flask","MongoDB","Vercel"],
            "best_practices": [
                "Responsive design",
                "Optimize performance",
                "Use secure authentication"
            ],
            "mistakes": [
                "No validation",
                "Poor UI/UX",
                "Ignoring SEO"
            ]
        }
    }

    default = {
        "solution": f"Professional guidance for: {question}. Learn concepts, implement projects, optimize workflows, and use industry-standard tools.",
        "references": [
            "https://www.kaggle.com/",
            "https://github.com/",
            "https://stackoverflow.com/"
        ],
        "tools": ["Python","GitHub","VS Code","Docker"],
        "best_practices": [
            "Write clean code",
            "Use version control",
            "Document your project"
        ],
        "mistakes": [
            "Skipping testing",
            "Ignoring scalability",
            "Poor planning"
        ]
    }

    return data.get(category, default)