import spacy
from spacy import displacy
nlp = spacy.load("en_core_web_sm")

sentence = (
    "Rakesh Was with Ramesh when they were in new york "
    "yash went with ayesha to the singapore trip for vacations "
    "pratik and dakshit were talking during the lab in the sanjivani college of engineering of kopargaon "
    "raj visited to rakul's house when she was sick "
    "Mohit went to vaijapur for the visit of the college animal welfare program "
    "Sneha traveled with Ankit to Pune for a weekend seminar on data science "
    "Rohit met Priya at the railway station before their journey to Hyderabad "
    "Karan and Meera were studying together in the Mumbai University library "
    "Aditya visited Shreya’s home in Delhi when she returned from vacation "
    "Neha went with Arjun to Nashik for the cultural festival at their college "
    

)
sentence_doc = nlp(sentence)

for ent in sentence_doc.ents:
    print(
        f"""
{ent.text = }
{ent.start_char = }
{ent.end_char = }
{ent.label_ = }
spacy.explain('{ent.label_}') = {spacy.explain(ent.label_)}"""
)
    
displacy.serve(sentence_doc, style="ent")