# 📝 Online Quiz Application

The Online Quiz Application is a simple web-based quiz built with Python and Streamlit as part of my Data Analytics course at Innomatics Research Labs (Batch 586). It replaces slow and error-prone manual checking by letting students take a quiz online and see their results instantly.

The student first enters their name, batch number and enrollment ID, and the app checks that no field is empty. After registration, five Python multiple-choice questions appear, and the student selects one option for each and submits. Once submitted, the answers are locked, and the app calculates the score and percentage and shows a result summary with an answer-wise review of what was right and wrong. A score of 80% or above shows "Excellent Performance!", 50% or above shows "Good Attempt! Keep Practicing.", and anything below 50% shows "Keep Learning and Try Again!"

The questions are stored as a list of dictionaries, and Streamlit's session state keeps track of the quiz progress, score and selected answers. To run it, install Streamlit with `pip install streamlit` and start the app with `streamlit run main.py`.

In the future, I plan to add more subjects, a quiz timer, a retake option, database storage for results and an admin panel to manage questions.

**Author:** Deepthi Sangireddy
