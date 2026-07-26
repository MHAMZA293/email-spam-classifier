"""
main.py

Full Email Spam Classifier Pipeline

Modes:

1. Train Model
    python main.py train

2. Test Demo Emails
    python main.py test

3. Interactive Prediction
    python main.py interactive


Pipeline:

Dataset
   |
   ↓
train.py
   |
   ↓
TF-IDF + ML Model
   |
   ↓
Saved Model Files

models/
    spam_model.pkl
    vectorizer.pkl
"""


import sys



# =================================================
# Import Training Functions
# =================================================

from train import (
    load_dataset,
    prepare_data,
    train_models,
    save_model
)



# =================================================
# Import Prediction Functions
# =================================================

from predict import (
    load_model,
    predict_email,
    display_result,
    demo_emails
)





# =================================================
# TRAINING PIPELINE
# =================================================

def train_pipeline():


    print("=" * 70)
    print("          EMAIL SPAM CLASSIFIER")
    print("          MODEL TRAINING PIPELINE")
    print("=" * 70)



    # ---------------------------------------------
    # Load Dataset
    # ---------------------------------------------

    print("\nLoading dataset...")

    df = load_dataset()



    print("\nDataset Preview")
    print("-" * 40)

    print(df.head())



    print("\nDataset Shape:")

    print(df.shape)





    # ---------------------------------------------
    # Prepare Data
    # ---------------------------------------------

    print("\nPreparing text features...")

    (
        X_train,
        X_test,
        y_train,
        y_test,
        vectorizer

    ) = prepare_data(df)





    # ---------------------------------------------
    # Train Models
    # ---------------------------------------------

    print("\nTraining ML models...")

    (
        model,
        best_name,
        results_df

    ) = train_models(

        X_train,
        X_test,
        y_train,
        y_test

    )





    # ---------------------------------------------
    # Save Model
    # ---------------------------------------------

    save_model(

        model,
        vectorizer,
        results_df

    )




    print("\n")

    print("=" * 70)
    print("TRAINING COMPLETED")
    print("=" * 70)


    print(
        f"Best Model Selected : {best_name}"
    )






# =================================================
# DEMO TESTING PIPELINE
# =================================================

def test_pipeline():


    print("=" * 70)
    print("          DEMO EMAIL PREDICTION")
    print("=" * 70)



    # Load saved model

    model, vectorizer = load_model()





    for index, email in enumerate(

        demo_emails,

        start=1

    ):


        print("\n")

        print(
            f"Example {index}"
        )

        print("-" * 70)



        print(email)



        result = predict_email(

            email,

            model,

            vectorizer

        )


        display_result(result)







# =================================================
# INTERACTIVE TERMINAL MODE
# =================================================

def interactive_mode():


    print("=" * 70)
    print("          INTERACTIVE SPAM CHECKER")
    print("=" * 70)



    print(
        "\nType an email message."
    )

    print(
        "Type 'exit' to close."
    )



    # Load model once

    model, vectorizer = load_model()





    while True:


        try:


            email = input(

                "\nEnter Email: "

            ).strip()





            if email.lower() in [

                "exit",
                "quit",
                "q"

            ]:


                print(

                    "\nThank you for using Spam Classifier."

                )

                break






            if email == "":


                print(

                    "Please enter email text."

                )

                continue






            result = predict_email(

                email,

                model,

                vectorizer

            )



            display_result(result)







        except KeyboardInterrupt:


            print(

                "\n\nProgram stopped."

            )

            break





        except EOFError:


            print(

                "\n\nGoodbye!"

            )

            break







# =================================================
# MAIN CONTROLLER
# =================================================

def main():



    if len(sys.argv) < 2:


        print(
"""
Email Spam Classifier

Usage:

Train model:
    python main.py train


Test demo emails:
    python main.py test


Interactive prediction:
    python main.py interactive

"""
        )


        return






    command = sys.argv[1].lower()





    if command == "train":


        train_pipeline()





    elif command == "test":


        test_pipeline()





    elif command == "interactive":


        interactive_mode()





    else:


        print(
            "Invalid option."
        )

        print(
"""
Available options:

train
test
interactive

"""
        )







# =================================================
# PROGRAM ENTRY POINT
# =================================================

if __name__ == "__main__":

    main()