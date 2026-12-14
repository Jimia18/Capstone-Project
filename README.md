
# Africa SMS Shield – SMS and Mobile Money Scam Detector

## An AI-powered SMS scam detection system that uses Natural Language Processing (NLP) and machine learning to identify potentially fraudulent mobile money and banking messages.

Project Links

* Live Application: https://scam-sms-cheker-capstone.streamlit.app
* Video Presentation: [Add video link here]
* Hugging Face Model: https://huggingface.co/jimiakiden/Scam-message-detector
* GitHub Repository: https://github.com/Jimia18/Capstone-Project

Group Members:

* Namukwaya Vanessa
* Kideni Jimia

⸻

##1. Problem Definition

Who is affected?

Mobile money and SMS users in Uganda and across Africa, particularly people who may have difficulty identifying fraudulent messages.

##What is the problem?

Users receive fraudulent SMS messages designed to steal money, PINs, OTPs and personal information.

Examples include:

* Fake mobile money reversal requests.
* Fake prize-winning notifications.
* Fraudulent loan offers.
* Fake account verification messages.

Proposed solution

We developed an AI-powered application that allows users to paste an SMS message and receive an assessment indicating whether it is likely to be a scam, looks legitimate or needs further checking.

The application also provides a confidence score and basic safety recommendations.

⸻

## 2. Dataset and Data Preparation

Item	Details
Dataset	Africa-Smishing
Source	Hugging Face Dataset
Original records	10,000
Dataset type	Synthetic SMS messages
Exact duplicate copies removed	1,547
Unique messages remaining	8,453
Patterns after masking digits	5,299
Self-collected messages	19 real SMS messages (15 genuine and 4 scam)
Data split	70% training, 15% validation and 15% testing
Random seed	42

Licence:mit

Data preparation approach

* Inspected dataset columns and records.
* Checked labels and missing values.
* Investigated duplicate SMS messages.
* Removed exact duplicate messages.
* Masked digits to identify repeated message patterns.
* Used only sms_text as the model input and label as the target.
* Grouped similar message templates to reduce data leakage between training, validation and test sets.

The group also collected 19 real SMS messages from personal phones. These were not used for training or evaluation because there were only four scam examples. The collected file is not publicly shared.

⸻

## 3. Exploratory Data Analysis (EDA)

After duplicate removal, approximately 48% of messages were legitimate and 52% were scams.

Message length

Scam messages were generally longer than legitimate messages.

* Median scam message length: approximately 82 characters.
* Median legitimate message length: approximately 68 characters.

Common phrases

Scam messages frequently contained phrases such as:

* update account
* bit ly
* tinyurl com
* click verify
* send pin

Legitimate messages commonly contained:

* new balance
* rewards earned
* payment reminder
* successful ref

Template repetition

The 8,453 unique messages reduced to 5,299 distinct patterns after masking numbers. This suggests that the synthetic dataset contains repeated message templates.

⸻

## 4. Methods and Model Development

We developed and compared two machine learning approaches.

Model 1: TF-IDF with Logistic Regression

TF-IDF (Term Frequency–Inverse Document Frequency) converts SMS messages into numerical features that a machine learning model can process.

Logistic Regression uses these features to classify messages as legitimate or scam.

The feature extraction process used:

* Word unigrams and bigrams.
* English stop-word removal.
* Digit removal.
* A vectoriser fitted on training data only.

Model 2: Fine-tuned DistilBERT

DistilBERT is a pretrained transformer-based language model. It processes words in context rather than treating them only as separate word features.

We fine-tuned DistilBERT for the two SMS categories:

* Legitimate
* Scam

The model was trained using the pattern-grouped training data and evaluated using the same held-out test set as Logistic Regression.

Evaluation approach

Both models were evaluated using:

* Accuracy
* Precision
* Recall
* F1-score
* Confusion matrices
* Leave-one-scam-type-out evaluation

⸻

## 5. Results and Model Evaluation

Test-set performance

Both models achieved perfect scores on the 1,402-message test set.

Model	Accuracy	Precision	Recall	F1-score
TF-IDF + Logistic Regression	1.00	1.00	1.00	1.00
Fine-tuned DistilBERT	1.00	1.00	1.00	1.00

These results indicate that the synthetic test messages were highly separable. The scores should therefore be treated as an upper bound, not evidence of real-world performance.

Generalisation to unseen scam types

We also tested how well each model detected scam categories that were excluded from its training data.

Evaluation	Logistic Regression	DistilBERT
Average scam recall	95.4%	88.8%
Average legitimate-message false alarm	0%	0%
Mobile money PIN theft recall	98.5%	29.9%
Lottery scam recall	100%	47.2%
Loan approval scam recall	62.6%	100%

Logistic Regression achieved higher average recall across the unseen scam categories.

DistilBERT performed better on some individual categories, including loan approval scams, but struggled with mobile money PIN theft and lottery scams.

Final model selection

TF-IDF with Logistic Regression was selected as the final model.

The reasons were:

* Higher average recall on unseen scam types.
* Simpler and more explainable model.
* Lower computational requirements.
* Easier and more efficient deployment.

DistilBERT was retained as the comparison model. The final Hugging Face repository and Streamlit application use Logistic Regression.

⸻

##6. Error Analysis

The unseen-scam evaluation revealed that some scam categories were more difficult to detect than others.

Logistic Regression

Loan approval scams were the main weakness, with a recall of 62.6%. Some messages used lender-style wording that resembled legitimate financial notifications.

DistilBERT

DistilBERT struggled with:

* Mobile money PIN theft messages, with 29.9% recall.
* Lottery scam messages, with 47.2% recall.

These results show why evaluating models on unfamiliar scam categories is important, even when their ordinary test-set scores are perfect.

⸻

##7. Responsible Use and Ethical Considerations

Potential risks

False negatives: A scam message may be classified as legitimate, potentially causing users to lose money or disclose sensitive information.

False positives: A genuine bank or mobile money notification may be classified as suspicious.

Over-trust: Users may treat the model’s prediction as a guarantee.

Risk mitigation

The application is designed as a warning and awareness tool, not a guarantee of message safety.

It:

* Displays a confidence score.
* Can return “Not enough to decide” when the message contains too few recognised words.
* Provides safety recommendations.
* Reminds users never to share their PINs or OTPs.

Users should independently verify suspicious messages through official service-provider channels.

⸻

##8. How to Run the Application Locally

Requirements

* Python 3.10 or a compatible Python version.
* Git.
* Internet connection.

Installation

Clone the repository:

git clone https://github.com/Jimia18/Capstone-Project.git

Move into the project directory:

cd Capstone-Project

Install dependencies:

pip install -r requirements.txt

Run the Streamlit application:

streamlit run app.py

Model hosting

The selected Logistic Regression model is hosted on Hugging Face:

https://huggingface.co/jimiakiden/Scam-message-detector

The Streamlit application downloads the model from Hugging Face when it runs. Model files and access tokens are not stored in the GitHub repository.

⸻

##9. Limitations and Future Improvements

Limitations

1. The training dataset is synthetic and template-based.
2. The 100% test scores do not guarantee real-world performance.
3. The dataset does not contain verified real-world Ugandan SMS messages.
4. Luganda and Swahili messages are not adequately represented.
5. Some scam categories remain challenging for the models.
6. The application analyses SMS text only; it does not verify sender identities or investigate the actual destination of links.

Future improvements

* Collect a larger, consented and anonymised dataset of real local SMS messages.
* Include more genuine mobile money and banking notifications.
* Add Luganda and Swahili language support.
* Explore multilingual transformer models.
* Evaluate the system on independent real-world messages.
* Improve detection of emerging scam techniques.
* Explore sender and URL analysis as additional safety features.

⸻

##10. Group Member Contributions

Namukwaya Vanessa

* Downloaded and loaded the Africa-Smishing dataset.
* Converted the dataset into a Pandas DataFrame.
* Reviewed dataset columns and records.
* Checked label distribution.
* Investigated missing values and duplicates.
* Documented the dataset source and initial findings.

Kideni Jimia 
* Handled duplicate messages.
* Prepared training, validation and testing datasets.
* Worked on model development and training.
* Evaluated and compared Logistic Regression and DistilBERT.
* Analysed model performance and errors.
* Worked on the Streamlit application.

Joint contributions

Both members contributed to application development, GitHub documentation, Hugging Face publishing, testing and the final video presentation.

⸻

11. Sources and Acknowledgements

Dataset

* Africa-Smishing Dataset – Hugging Face

Model

* Africa SMS Shield – Hugging Face Model

Technologies and libraries

* Python
* Pandas and NumPy
* Scikit-learn
* PyTorch
* Hugging Face Transformers
* Streamlit
* Gradio
* Hugging Face Hub
* Joblib
* Matplotlib and Seaborn

AI assistance

Claude (Anthropic) was used as an assistant for code structure, debugging and drafting text. The group ran the code, checked the results and can explain the project implementation.

⸻

Disclaimer: Africa SMS Shield is an academic project developed for educational and research purposes. It is not a financial security guarantee and should not replace official verification of suspicious messageDisclaimer: Africa SMS Shield is an academic project developed for educational and research purposes. It is not a financial security guarantee and should not replace official verification of suspicious messages.
