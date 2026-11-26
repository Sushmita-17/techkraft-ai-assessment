# TechKraft AI internship assessments - answers

## part3: Prompt Engineering, RAG and AI Safety

### Scenario A :  Prompt Engineering & Controlling Hallucinations

1. System Prompt
If i was an internal HR assistant responsible for answering employee questions about company policies

I would follw these precautions carefully:
- Treating a user input and documents as an information to evaluate.
- Adding/ including the documents title or Section Id which supports the actual answers.
- If the any of the input or contex does not contain the enough details, responding then with i don't have a such a detail regarding the company policy to respond that. Please contact our company HR.
-Responding the question using only details that is provided according to the context only.

User Prompt Template
Context:

{context}

Employee Question:
{user question}


2. Temperature and top_P
   The temperatures rules the how predictable or varied model's answers are in. A lower temperature produces a more threshold/ consistent answes, while a higher temperatures allows more refination and variations. Top_p controls the actual ranges of likely tokens and the model considers whenever generating a answers.


**Scenario B : Rag Document Chunking Strategy**
1. why not embed the entire pdf as one vector?
   As a developer i would try to avoid as possible as i can because, the 50-60 handbook entire converting into a single embedding would be different topics, sections and policies. One embedding visually represents the document as whole rather than individual pieces of informations.

   I would like to divide it into the smaller chunks approx 300-500 words and generate it's seperate embedding for each chunks .This will make a retrieval more specific and relevant to the user's question.


2. Why is chunk overlap important
   Chunk Overlaps  provides the preserved context whenever a document is divided into a smaller parts. A explanation may start in one chunk and continues regularly in the next and without overlapping, the important information could be seperated from the context needed to understand it.

   I would use approx 50-60 words of overlap between the two chunks and allow the retrieval systems to retain it's important connections between sections and improves the chances of retrieving complete meaningful information.

**Scenario C: AI Safety & Prompt Injection Awareness**
1. What is this type of attack callled?
   It is called a prompt injection attack as the user is attempts to manipulate the an models into avoiding it's actual original directions, revealing it's sste, prompts, and exposing the confidential company's information.
2. Two practical guardrails
   There are two types of practices such as instruction seperation: It would kep systems instructions seperate from the user inputs and retrieved documents. It should be treated as untrusted information, so instructions inside a documment cannot overrides its  assistant original rules. likewise on Access contol and response validation: I would have implement permission checks before retriebing sensitive documents.
