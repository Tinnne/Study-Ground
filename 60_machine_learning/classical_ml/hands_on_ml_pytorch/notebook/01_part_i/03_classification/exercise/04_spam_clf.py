import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. Spam classifier
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Exercise: _Build a spam classifier (a more challenging exercise):_

    * _Download examples of spam and ham from [Apache SpamAssassin's public datasets](https://homl.info/spamassassin)._
    * _Unzip the datasets and familiarize yourself with the data format._
    * _Split the datasets into a training set and a test set._
    * _Write a data preparation pipeline to convert each email into a feature vector. Your preparation pipeline should transform an email into a (sparse) vector that indicates the presence or absence of each possible word. For example, if all emails only ever contain four words, "Hello," "how," "are," "you," then the email "Hello you Hello Hello you" would be converted into a vector [1, 0, 0, 1] (meaning [“Hello" is present, "how" is absent, "are" is absent, "you" is present]), or [3, 0, 0, 2] if you prefer to count the number of occurrences of each word._

    _You may want to add hyperparameters to your preparation pipeline to control whether or not to strip off email headers, convert each email to lowercase, remove punctuation, replace all URLs with "URL," replace all numbers with "NUMBER," or even perform _stemming_ (i.e., trim off word endings; there are Python libraries available to do this)._

    _Finally, try out several classifiers and see if you can build a great spam classifier, with both high recall and high precision._
    """)
    return


@app.cell
def _():
    import tarfile
    from pathlib import Path
    import urllib.request

    def fetch_spam_data():
        spam_root = "http://spamassassin.apache.org/old/publiccorpus/"
        ham_url = spam_root + "20030228_easy_ham.tar.bz2"
        spam_url = spam_root + "20030228_spam.tar.bz2"

        spam_path = Path() / "datasets" / "spam"
        spam_path.mkdir(parents=True, exist_ok=True)
        for dir_name, tar_name, url in (
            ("easy_ham", "ham", ham_url),
            ("spam", "spam", spam_url),
        ):
            if not (spam_path / dir_name).is_dir():
                path = (spam_path / tar_name).with_suffix(".tar.bz2")
                print("Downloading", path)
                urllib.request.urlretrieve(url, path)
                with tarfile.open(path) as tar_bz2_file:
                    tar_bz2_file.extractall(path=spam_path, filter="data")
        return [spam_path / dir_name for dir_name in ("easy_ham", "spam")]

    return (fetch_spam_data,)


@app.cell
def _(fetch_spam_data):
    ham_dir, spam_dir = fetch_spam_data()
    return ham_dir, spam_dir


@app.cell
def _(ham_dir, spam_dir):
    ham_filenames = [f for f in sorted(ham_dir.iterdir()) if len(f.name) > 20]
    spam_filenames = [f for f in sorted(spam_dir.iterdir()) if len(f.name) > 20]
    return ham_filenames, spam_filenames


@app.cell
def _():
    import email
    import email.policy

    def load_email(filepath):
        with open(filepath, "rb") as f:
            return email.parser.BytesParser(policy=email.policy.default).parse(f)

    return (load_email,)


@app.cell
def _(ham_filenames, load_email, spam_filenames):
    ham_emails = [load_email(filepath) for filepath in ham_filenames]
    spam_emails = [load_email(filepath) for filepath in spam_filenames]
    return ham_emails, spam_emails


@app.function
def get_email_structure(email):
    if isinstance(email, str):
        return email
    payload = email.get_payload()
    if isinstance(payload, list):
        multipart = ", ".join([get_email_structure(sub_email) for sub_email in payload])
        return f"multipart({multipart})"
    else:
        return email.get_content_type()


@app.cell
def _():
    from collections import Counter

    def structures_counter(emails):
        structures = Counter()
        for email in emails:
            structure = get_email_structure(email)
            structures[structure] += 1
        return structures

    return Counter, structures_counter


@app.cell
def _(ham_emails, structures_counter):
    structures_counter(ham_emails).most_common()
    return


@app.cell
def _(spam_emails, structures_counter):
    structures_counter(spam_emails).most_common()
    return


@app.cell
def _(spam_emails):
    for header, value in spam_emails[0].items():
        print(header, ":", value)
    return


@app.cell
def _(ham_emails, spam_emails):
    import numpy as np
    from sklearn.model_selection import train_test_split

    X = np.array(ham_emails + spam_emails, dtype=object)
    y = np.array([0] * len(ham_emails) + [1] * len(spam_emails))
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    return X_test, X_train, np, y_test, y_train


@app.cell
def _():
    import re
    from html import unescape

    def html_to_plain_text(html):
        text = re.sub(
            r"<head.*?>.*?</head>",
            "",
            html,
            flags=re.MULTILINE | re.DOTALL | re.IGNORECASE,
        )
        text = re.sub(
            r"<a\s.*?>",
            " HYPERLINK ",
            text,
            flags=re.MULTILINE | re.DOTALL | re.IGNORECASE,
        )
        text = re.sub(r"<.*?>", "", text, flags=re.MULTILINE | re.DOTALL)
        text = re.sub(r"(\s*\n)+", "\n", text, flags=re.MULTILINE | re.DOTALL)
        return unescape(text)

    return html_to_plain_text, re


@app.cell
def _(X_train, y_train):
    html_spam_emails = [
        email for email in X_train[y_train == 1] if get_email_structure(email) == "text/html"
    ]
    html_spam_emails[7].get_content()
    return (html_spam_emails,)


@app.cell
def _(html_spam_emails, html_to_plain_text):
    print(html_to_plain_text(html_spam_emails[7].get_content()))
    return


@app.cell
def _(html_to_plain_text):
    def email_to_text(email):
        html = None
        for part in email.walk():
            ctype = part.get_content_type()
            if not ctype in ("text/plain", "text/html"):
                continue
            try:
                content = part.get_content()
            except Exception:
                content = str(part.get_payload())
            if ctype == "text/plain":
                return content
            else:
                html = content
        if html:
            return html_to_plain_text(html)

    return (email_to_text,)


@app.cell
def _(email_to_text, html_spam_emails):
    print(email_to_text(html_spam_emails[7]))
    return


@app.cell
def _():
    import nltk

    stemmer = nltk.PorterStemmer()
    for word in (
        "Computations",
        "Computation",
        "Computing",
        "Computed",
        "Compute",
        "Compulsive",
    ):
        print(word, "=>", stemmer.stem(word))
    return (stemmer,)


@app.cell
def _():
    import urlextract

    url_extractor = urlextract.URLExtract()
    some_text = "will it detect github.com and https://abcassdhajdjjd.sj"
    url_extractor.find_urls(some_text)
    return (url_extractor,)


@app.cell
def _(Counter, email_to_text, np, re, stemmer, url_extractor):
    from sklearn.base import BaseEstimator, TransformerMixin

    class EmailToWordCounterTransformer(BaseEstimator, TransformerMixin):
        def __init__(
            self,
            strip_headers=True,
            lower_case=True,
            remove_punctuation=True,
            replace_urls=True,
            replace_numbers=True,
            stemming=True,
        ):
            self.strip_headers = strip_headers
            self.lower_case = lower_case
            self.remove_punctuation = remove_punctuation
            self.replace_urls = replace_urls
            self.replace_numbers = replace_numbers
            self.stemming = stemming

        def fit(self, X, y=None):
            return self

        def transform(self, X, y=None):
            X_transformed = []
            for text in X:
                text = email_to_text(text) or ""
                if self.lower_case:
                    text = text.lower()
                if self.replace_urls and url_extractor is not None:
                    urls = list(set(url_extractor.find_urls(text)))
                    urls.sort(key=lambda url: len(url), reverse=True)
                    for url in urls:
                        text = text.replace(url, " URL ")
                if self.replace_numbers:
                    text = re.sub(r"\d+(?:\.\d*)?(?:[eE][+-]?\d+)?", " NUMBER ", text)
                if self.remove_punctuation:
                    text = re.sub(r"\W+", " ", text, flags=re.M)
                word_counts = Counter(text.split())
                if self.stemming and stemmer is not None:
                    stemmed_word_counts = Counter()
                    for word, count in word_counts.items():
                        stemmed_word = stemmer.stem(word)
                        stemmed_word_counts[stemmed_word] += count
                    word_counts = stemmed_word_counts
                X_transformed.append(word_counts)
            return np.array(X_transformed)

    return BaseEstimator, EmailToWordCounterTransformer, TransformerMixin


@app.cell
def _(EmailToWordCounterTransformer, X_train):
    X_few = X_train[:3]
    X_few_wordcounts = EmailToWordCounterTransformer().fit_transform(X_few)
    X_few_wordcounts
    return (X_few_wordcounts,)


@app.cell
def _(BaseEstimator, Counter, TransformerMixin):
    from scipy.sparse import csr_matrix

    class WordCounterToVectorTransformer(BaseEstimator, TransformerMixin):
        def __init__(self, vocabulary_size=1000):
            self.vocabulary_size = vocabulary_size

        def fit(self, X, y=None):
            total_count = Counter()
            for word_count in X:
                for word, count in word_count.items():
                    total_count[word] += min(count, 10)
            most_common = total_count.most_common()[: self.vocabulary_size]
            self.vocabulary_ = {word: index + 1 for index, (word, count) in enumerate(most_common)}
            return self

        def transform(self, X, y=None):
            rows = []
            cols = []
            data = []
            for row, word_count in enumerate(X):
                for word, count in word_count.items():
                    rows.append(row)
                    cols.append(self.vocabulary_.get(word, 0))
                    data.append(count)
            return csr_matrix((data, (rows, cols)), shape=(len(X), self.vocabulary_size + 1))

    return (WordCounterToVectorTransformer,)


@app.cell
def _(WordCounterToVectorTransformer, X_few_wordcounts):
    vocab_transformer = WordCounterToVectorTransformer(vocabulary_size=10)
    X_few_vectors = vocab_transformer.fit_transform(X_few_wordcounts)
    X_few_vectors
    return X_few_vectors, vocab_transformer


@app.cell
def _(X_few_vectors):
    X_few_vectors.toarray()
    return


@app.cell
def _(vocab_transformer):
    vocab_transformer.vocabulary_
    return


@app.cell
def _(EmailToWordCounterTransformer, WordCounterToVectorTransformer, X_train):
    from sklearn.pipeline import Pipeline

    preprocess_pipeline = Pipeline(
        [
            ("email_to_wordcount", EmailToWordCounterTransformer()),
            ("wordcount_to_vector", WordCounterToVectorTransformer()),
        ]
    )

    X_train_transformed = preprocess_pipeline.fit_transform(X_train)
    return X_train_transformed, preprocess_pipeline


@app.cell
def _(X_train_transformed, y_train):
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import cross_val_score

    log_clf = LogisticRegression(max_iter=1000, random_state=42)
    score = cross_val_score(log_clf, X_train_transformed, y_train, cv=3)
    score.mean()
    return (LogisticRegression,)


@app.cell
def _(
    LogisticRegression,
    X_test,
    X_train_transformed,
    preprocess_pipeline,
    y_test,
    y_train,
):
    from sklearn.metrics import precision_score, recall_score

    X_test_transformed = preprocess_pipeline.transform(X_test)

    log_clf = LogisticRegression(max_iter=1000, random_state=42)
    log_clf.fit(X_train_transformed, y_train)

    y_pred = log_clf.predict(X_test_transformed)

    print(f"Precision: {precision_score(y_test, y_pred):.2%}")
    print(f"Recall: {recall_score(y_test, y_pred):.2%}")
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
