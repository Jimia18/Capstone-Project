# SMS and Mobile Money Scam Detector

### Live app: <br>
### Video presentation: <br>
### Group members: Namukwaya Vanessa ,Kideni Jimia

## 1. Problem definition

Who is affected (mobile money users in Uganda, especially first-time and elderly users), what goes wrong (fake reversal, "you have won" and verification messages that steal PINs and money), and how this app helps (paste a message, see whether it looks like a scam).

## 2.  Data
Item	Details
Public dataset	UCI SMS Spam Collection: [link], licence: [add]
Self-collected data	Number of messages, how collected, how anonymised, which are real vs written by us
Cleaning	Duplicates removed, text normalised, labels checked
Split	Train / validation / test: [sizes and method, with random seed]
## 3. Exploratory data analysis
Class distribution
Insight 2 (e.g. message length by class) <br>
Insight 3 (e.g. most common words in scams)
## 4. Methods
Baseline: TF-IDF + Logistic Regression <br>
Stronger model: fine-tuned [DistilBERT / other], hosted on Hugging Face Hub: [link]
## 5. Results
Model	Precision	Recall	F1
Baseline			
Fine-tuned transformer			

Confusion matrix: [image] Error analysis: examples of misclassified messages and likely causes.

## 6. Responsible use
Who could be harmed by false negatives (scam marked safe) and false positives (genuine message marked scam)
Bias in the data (mostly English, foreign-origin spam, small local sample)

## 7. How to run
bash
git clone https://github.com/Jimia18/Capstone-Project.git <br>
cd https://github.com/Jimia18/Capstone-Project.git <br>
pip install -r requirements.txt
streamlit run app/app.py

Notebooks should be run in order: 01 to 04.

## 8. Limitations and possible improvements
Limitations
Future work (more Luganda and Swahili data, larger local dataset)
## 9. Member contributions
 Namukwaya Vanessa:<br>
 Kideni Jimia:

## 11. Sources and acknowledgements
Datasets, pretrained models, libraries, and any code or text adapted from elsewhere.
