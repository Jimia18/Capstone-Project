# SMS and Mobile Money Scam Detector

### Live app : https://scam-sms-cheker-capstone.streamlit.app
### Video presentation: [add video link here]
### Model on Hugging Face: https://huggingface.co/jimiakiden/Scam-message-detector
### Group members: Namukwaya Vanessa, Kideni Jimia

## 1. Problem definition

**Who is affected:** mobile money and SMS users in Uganda and across Africa, especially first-time and elderly users, who receive fake reversal requests ("I sent you money by mistake"), "you have won" prize messages, loan offers and account-verification texts that steal PINs and money.

**What goes wrong:** a user trusts the message, clicks a link or shares a PIN, and loses money. Genuine operator messages and promotions look similar, so people cannot easily tell the difference.

**How this app helps:** the user pastes a message and the app says whether it looks like a scam, looks legitimate, or that it cannot decide, with a confidence score, the words that influenced the result, and plain advice (for example, never share your PIN).

## 2. Data

| Item | Details |
|---|---|
| Public dataset | Africa-Smishing, `electricsheepafrica/africa-smishing` on Hugging Face. 10,000 records, all marked synthetic. Licence: [add licence from the dataset page] |
| Self-collected data | The group collected 19 real SMS from its own phones (15 genuine, 4 scam). Only 4 scam examples were available, so they were **not** used for training or evaluation, and the file is not published. One real MTN promotion was used to test the app, which declined to decide on it |
| Cleaning | Columns, labels and missing values checked; 1,547 exact duplicates removed (8,453 unique messages); digits masked to find 5,299 distinct message patterns |
| Split | 70 / 15 / 15 into train (5,774), validation (1,277) and test (1,402). Messages that differ only in digits are grouped so no template appears in two sets. Random seed 42 |

## 3. Exploratory data analysis

- **Class distribution:** about 48% legitimate and 52% scam after removing duplicates, so the classes are roughly balanced.
- **Message length:** scam messages are longer. The median is about 82 characters for scams against about 68 for legitimate messages, and scams reach 129 characters. Word counts differ much less.
- **Most common phrases:** scam messages are dominated by link and action phrases (`update account`, `bit ly`, `tinyurl com`, `click verify`, `send pin`). Legitimate messages are transactional (`new balance`, `rewards earned`, `payment reminder`, `successful ref`).
- **Template repetition:** 8,453 unique messages reduce to 5,299 patterns once numbers are masked, which shows the dataset is built from repeated templates.

## 4. Methods

- **Features:** TF-IDF on single words and word pairs, with English stop words and digits removed. The vectoriser is fitted on training data only.
- **Baseline:** TF-IDF with Logistic Regression.
- **Stronger and alternative models:** Multinomial Naive Bayes, Linear SVM, a neural network on TF-IDF vectors, and a neural network with learned word embeddings.
- **Evaluation:** accuracy, precision, recall and F1 with a confusion matrix on the test set, plus a leave-one-scam-type-out test that measures recall on scam types the model never saw in training.
- **Final model:** Logistic Regression, hosted on the Hugging Face Hub (link above). It was chosen for the best generalisation to unseen scam types, simplicity and readable word weights.

## 5. Results

**Test set (1,402 messages):** all five models score 1.00 on accuracy, precision, recall and F1, so the test set cannot separate them. This reflects how easily the synthetic classes separate, so treat it as an upper bound.

| Model | Precision | Recall | F1 |
|---|---|---|---|
| Logistic Regression (baseline, final) | 1.00 | 1.00 | 1.00 |
| Naive Bayes | 1.00 | 1.00 | 1.00 |
| Linear SVM | 1.00 | 1.00 | 1.00 |
| Neural network (TF-IDF) | 1.00 | 1.00 | 1.00 |
| Neural network (embeddings) | 1.00 | 1.00 | 1.00 |

**Confusion matrix (final model, test set):**

| | Predicted legitimate | Predicted scam |
|---|---|---|
| Actual legitimate | 716 | 0 |
| Actual scam | 0 | 686 |

**Recall on unseen scam types** (each type held out of training in turn):

| Model | Average recall | Loan approval scams |
|---|---|---|
| **Logistic Regression** | **0.954** | **0.626** |
| Linear SVM | 0.941 | 0.495 |
| Neural network (TF-IDF) | 0.923 | 0.523 |
| Naive Bayes | 0.922 | 0.523 |
| Neural network (embeddings) | 0.628 | 0.047 |

**Error analysis**
- The models make no errors on the test set, so the informative errors appear on unseen scam types. The weakest case is **loan approval scams**. The missed messages use lender-style wording ("Instant loan! Get ... Processing fee ...", "Your loan of ... has been approved by [bank]. Accept: t.me/...") and Telegram links, and resemble genuine loan notices. The model also learned `disbursed` and `repay` as legitimate words.
- On **real messages outside the dataset vocabulary**, the first version of the app labelled ordinary chat as a scam because the model leans slightly towards scam when it recognises almost no words (about 0.68 score). The app now says "Not enough to decide" when fewer than 3 words are recognised and only says "Likely scam" at 80% confidence or higher. A real MTN promotion ("Get up to ... CASHBACK when you buy a ... DATA bundle via the MoMoApp ...") also got "Not enough to decide".
- Adding more complex models did not help: the neural networks were no better than logistic regression, and the embedding network was the weakest on unseen scam types.

## 6. Responsible use

- **False negatives (scam marked safe):** a user may click a link, lose money or share a PIN. Elderly and first-time mobile money users are at greatest risk, and may over-trust the result.
- **False positives (genuine message marked scam):** a real bank, operator or payment message may be ignored or blocked, which could delay a genuine transaction.
- **Bias in the data:** the data is synthetic and template-based, mostly English, with no Luganda or Swahili and no genuine Ugandan SMS. Real scammers change their wording to avoid filters.
- **Mitigation:** the app is a warning aid and not a guarantee. It shows a confidence score, declines to decide on unfamiliar messages, and tells users never to share a PIN.

## 7. How to run

```bash
git clone https://github.com/Jimia18/Capstone-Project.git
cd Capstone-Project
pip install -r requirements.txt
streamlit run app.py
```

The app downloads the trained model from the Hugging Face Hub, so no model files are stored in this repository. The single notebook in `notebooks/` contains data preparation, EDA, modelling, evaluation and the model upload. Open it in Google Colab and use **Run all**.

## 8. Limitations and possible improvements

**Limitations**
- Synthetic, template-based training data. The 100% test scores are an upper bound and do not predict real-world performance.
- No real Ugandan SMS, no Luganda or Swahili, and little coverage of genuine promotions.
- Weak on scam types that resemble legitimate offers, such as loans.
- Text only: the sender ID and the real destination of links are not checked.

**Future work**
- Collect a larger set of consented, anonymised local SMS, including genuine promotions, and retrain.
- Add Luganda and Swahili messages.
- Fine-tune a multilingual transformer and compare it with the linear model.
- Evaluate on real messages before any real-world use.

## 9. Member contributions

- **Namukwaya Vanessa:** dataset download and loading, conversion to a DataFrame, column review, label and missing-value checks.
- **Kideni Jimia:** data cleaning and duplicate handling, train/validation/test split, exploratory data analysis, model evaluation and testing.
- **Both:** worked on the application, GitHub repo ,huggingface model and the presentation video

## 10. Sources and acknowledgements

- **Dataset:** Africa-Smishing, `electricsheepafrica/africa-smishing` (Hugging Face).
- **Libraries:** scikit-learn, TensorFlow/Keras, pandas, NumPy, SciPy, Streamlit, huggingface_hub, joblib, matplotlib, seaborn.
- **MTN Uganda public pages** were consulted to understand how MoMo promotions are described.
- **AI assistance:** Claude (Anthropic) was used as an assistant for code structure, debugging and drafting text. The group ran all code, checked the results and can explain every part. [edit if this does not match how you used it]
