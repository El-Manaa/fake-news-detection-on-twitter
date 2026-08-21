# Fake news detection on Twitter social media platform
### (The account is currently deactivated)

A graduation project about detecting Fake News on the X Platform (formally Twitter), it consists of:

- An actually deleted Twitter Bot account: https://twitter.com/ManaaBot

- main.py

- ManaaBot.py:
    Consists of Twitter API and Client objects and other functions like extracting the tweets' texts and interpreting the claim truthfulness
    It also uses the Google Search API to get many results that are related to the claim.

- ManaaDB.py:
    Consists of PostgreSQL database connection object.

- ManaaText.py:
    Where the claim is analyzed with many methods (sentiments, meanings and structures of the sentences).

- pa_clf.pkl:
    Is a Pickle file of the Passive Aggressive Classifier used for the classification of the News.

- tfidf_vect.pkl:
    Is a TFIDF transformer used for the conversion of a sentence to a numerical vector.

