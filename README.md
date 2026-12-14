Africa SMS Shield – SMS and Mobile Money Scam Detector

An AI-powered SMS scam detection system that uses Natural Language Processing (NLP) and machine learning to identify potentially fraudulent mobile money and banking messages.

Project Links

* Live Application: https://scam-sms-cheker-capstone.streamlit.app
* Video Presentation: [Add video link here]
* Hugging Face Model: https://huggingface.co/jimiakiden/Scam-message-detector
* GitHub Repository: https://github.com/Jimia18/Capstone-Project

Group Members:

* Namukwaya Vanessa
* Kideni Jimia

⸻

1. Problem Definition

Who is affected?

Mobile money and SMS users in Uganda and across Africa, particularly first-time and elderly users, who receive fraudulent messages designed to steal money, PINs and personal information.

Examples include:

* Fake mobile money reversal requests, such as “I sent you money by mistake.”
* Fake prize-winning notifications.
* Fraudulent loan offers.
* Fake account verification messages.

What is the problem?

Users may trust fraudulent messages, click malicious links or share their PINs and other sensitive information, resulting in financial losses. Genuine operator notifications and promotions can also look similar to scam messages, making it difficult for users to distinguish between them.

Proposed solution

We developed an AI-powered application that allows users to paste an SMS message and receive a classification indicating whether the message is likely to be a scam, likely legitimate or whether there is not enough information to make a decision.

The application also provides a confidence score, highlights influential words and offers basic safety recommendations.

⸻

2. Dataset and Data Preparation

Item	Details
Dataset	Africa-Smishing
Source	Hugging Face Dataset
Original records	10,000
Dataset type	Synthetic SMS messages
Licence	[Add licence from dataset page]
Self-collected messages	19 real SMS messages (15 genuine and 4 scam)
Training and evaluation	Self-collected messages were not used because the scam examples were insufficient.
Cleaning	Missing-value checks, duplicate investigation and text cleaning
Duplicate handling	1,547 repeated copies removed, leaving 8,453 unique messages
Message patterns	5,299 distinct patterns after masking digits
Data split	70% training, 15% validation and 15% testing
Random seed	42

Data preparation approach

* Inspected dataset columns and records.
* Checked labels and missing values.
* Investigated duplicate SMS messages.
* Removed exact duplicate messages.
* Masked digits to identify repeated message patterns.
* Used only sms_text as the model input and label as the target.
* Grouped similar message templates to reduce data leakage between training, validation and test sets.

The group also collected 19 real SMS messages from personal phones. These were not included in model training or evaluation because only four scam examples were available. The collected file is not publicly shared.

One genuine MTN promotion was used for application testing, and the application returned “Not enough to decide.”

⸻

3. Exploratory Data Analysis (EDA)

The following insights were observed during exploratory data analysis:

Class distribution

After duplicate removal, approximately 48% of messages were legitimate and 52% were scams. This indicates that the dataset was relatively balanced.

Message length

Scam messages were generally longer than legitimate messages.

* Median scam message length: approximately 82 characters.
* Median legitimate message length: approximately 68 characters.
* Scam messages reached approximately 129 characters.

Word counts showed smaller differences between the two classes.

Common phrases

Scam messages frequently contained phrases such as:

* update account
* bit ly
* tinyurl com
* click verify
* send pin

Legitimate messages commonly contained phrases such as:

* new balance
* rewards earned
* payment reminder
* successful ref

Template repetition

The 8,453 unique messages reduced to 5,299 distinct patterns after masking numbers. This suggests that the synthetic dataset contains repeated message templates.

⸻

4. Methods and Model Development

Feature extraction

We used Term Frequency–Inverse Document Frequency (TF-IDF) to convert SMS messages into numerical features that machine learning models could process.

The feature extraction process used:

* Single words (unigrams).
* Word pairs (bigrams).
* English stop-word removal.
* Digit removal.
* A vectoriser fitted on training data only.

Models investigated

The project explored the following models:

1. TF-IDF with Logistic Regression.
2. Multinomial Naive Bayes.
3. TF-IDF with Linear Support Vector Machine (Linear SVM).
4. Neural network using TF-IDF features.
5. Neural network using learned word embeddings.

Evaluation approach

Models were evaluated using:

* Accuracy.
* Precision.
* Recall.
* F1-score.
* Confusion matrix.
* Leave-one-scam-type-out evaluation to measure performance on scam categories not seen during training.

Final model

TF-IDF with Logistic Regression was selected as the final model because it achieved the strongest average recall on unseen scam types, while remaining simple, efficient and easier to interpret.

The trained model is published on the Hugging Face Hub.

⸻

5. Results and Model Evaluation

Test-set performance

The test set contained 1,402 messages.

All five investigated models achieved 1.00 for accuracy, precision, recall and F1-score.

These results indicate that the synthetic test messages were highly separable. Therefore, the scores should be treated as an upper bound rather than evidence of real-world performance.

Model	Precision	Recall	F1-score
Logistic Regression	1.00	1.00	1.00
Naive Bayes	1.00	1.00	1.00
Linear SVM	1.00	1.00	1.00
Neural Network (TF-IDF)	1.00	1.00	1.00
Neural Network (Embeddings)	1.00	1.00	1.00

Confusion Matrix – Final Model

Actual / Predicted	Legitimate	Scam
Actual legitimate	716	0
Actual scam	0	686

Recall on unseen scam types

Each scam type was held out of training in turn to evaluate how well the models generalised to unfamiliar scam categories.

Model	Average Recall	Loan Approval Scams
Logistic Regression	0.954	0.626
Linear SVM	0.941	0.495
Neural Network (TF-IDF)	0.923	0.523
Naive Bayes	0.922	0.523
Neural Network (Embeddings)	0.628	0.047

Logistic Regression achieved the highest average recall of 95.4% on unseen scam types and was therefore selected as the final model.

Error Analysis

Unseen loan approval scams

Loan approval scams were the most challenging category. Some messages used lender-style wording, including instant loan offers, processing fees and loan approval notifications. These messages sometimes resembled genuine financial notifications.

The model also learned some words, such as disbursed and repay, as indicators of legitimate messages.

Messages outside the training vocabulary

The initial application sometimes classified ordinary messages as scams when it recognised very few words.

To address this, the application was improved to:

* Return “Not enough to decide” when fewer than three words are recognised.
* Display “Likely scam” only when the confidence score reaches at least 80%.

A genuine MTN promotion was also tested and received a “Not enough to decide” result.

Model complexity

The more complex neural network models did not outperform Logistic Regression on the unseen scam-type evaluation. The embedding-based network performed particularly poorly.

⸻

6. Responsible Use and Ethical Considerations

Potential risks

False negatives: A scam message may be classified as legitimate, potentially causing users to lose money or disclose sensitive information.

False positives: A genuine bank, mobile money or payment notification may be classified as suspicious, causing users to ignore important information.

Dataset limitations and bias

* The training dataset is synthetic and template-based.
* It does not represent verified real-world Ugandan SMS messages.
* It contains limited language diversity, particularly for Luganda and Swahili.
* Real scammers frequently change their wording to avoid detection.

Risk mitigation

The application is designed as a warning and awareness tool, not a guarantee of message safety.

It:

* Displays a confidence score.
* Can return “Not enough to decide” for unfamiliar messages.
* Provides safety recommendations.
* Reminds users never to share their mobile money PINs or OTPs.

Users should independently verify suspicious messages through official service-provider channels.

⸻

7. How to Run the Application Locally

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

The trained model is hosted on the Hugging Face Hub:

https://huggingface.co/jimiakiden/Scam-message-detector

The application downloads the model from Hugging Face when it runs. Model files and access tokens are not stored in the GitHub repository.

The project notebook contains the data preparation, EDA, modelling, evaluation and model-publishing workflow. It can be opened using Google Colab.

⸻

8. Limitations and Future Improvements

Limitations

1. The training dataset is synthetic and template-based.
2. The 100% test scores do not guarantee real-world performance.
3. There is limited coverage of genuine Ugandan SMS messages.
4. Luganda and Swahili messages are not adequately represented.
5. Loan-related scam messages remain challenging.
6. The application analyses SMS text only; it does not verify sender identities or investigate the actual destination of links.

Future improvements

* Collect a larger, consented and anonymised dataset of real local SMS messages.
* Include more genuine mobile money and banking promotions.
* Add Luganda and Swahili language support.
* Explore multilingual transformer models.
* Evaluate the system on independent real-world messages.
* Improve detection of loan-related and emerging scam techniques.
* Explore sender and URL analysis as additional safety features.

⸻

9. Group Member Contributions

Namukwaya Vanessa

* Downloaded and loaded the Africa-Smishing dataset.
* Converted the dataset into a Pandas DataFrame.
* Reviewed dataset columns and records.
* Checked label distribution.
* Investigated missing values and duplicates.
* Documented the dataset source and initial findings.

Kideni Jimia

* Cleaned and prepared SMS messages.
* Handled duplicate messages.
* Prepared training, validation and testing datasets.
* Conducted model development and training.
* Evaluated and compared machine learning models.
* Analysed model performance and errors.
* Worked on the Streamlit application.

Joint contributions

Both members contributed to the application development, GitHub repository, Hugging Face model publishing, testing and final video presentation.

⸻

10. Sources and Acknowledgements

Dataset

* Africa-Smishing Dataset – Hugging Face

Model

* Africa SMS Shield – Hugging Face Model

Technologies and libraries

* Python
* Pandas and NumPy
* Scikit-learn
* TensorFlow/Keras
* SciPy
* Streamlit
* Hugging Face Hub
* Joblib
* Matplotlib and Seaborn

Additional sources

* MTN Uganda public pages were consulted to understand how mobile money promotions are described.

AI assistance

Claude (Anthropic) was used as an assistant for code structure, debugging and drafting text. The group ran the code, checked the results and can explain the project implementation.

⸻

Disclaimer: Africa SMS Shield is an academic project developed for educational and research purposes. It is not a financial security guarantee and should not replace official verification of suspicious messages.