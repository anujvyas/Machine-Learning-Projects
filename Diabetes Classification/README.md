![DC](readme-resources/diabetes-banner.png)

## Deployed Web App
If you want to view the deployed model, then go to following links mention below: <br />
• GitHub: _https://github.com/anujvyas/Diabetes-Prediction-Deployment_ <br />
• Web App: _https://predicting-diabetes.herokuapp.com/_



######             Contribution     ###########

## Maithilya Patle contribution for Techsara Assissment 
 I introduced an automated deployment gate that compares a newly trained model against a production baseline using an explicit F1-score improvement threshold. The pipeline proceeds to deployment only if the new model exceeds the baseline performance by the defined margin, ensuring controlled and reproducible model promotion within the MLOps lifecycle.

 ## Logic 
 This prevents the deployment of weaker models and ensures that only models meeting or exceeding production performance are approved. It acts as a decision-making logic for model deployment.

  1. What you chose to implement and why.

I selected the diabetes classification project and focused on upgrading it from a purely experimental model to a more production-ready workflow. The original project trained and evaluated a model but lacked a mechanism to prevent performance regression during deployment. To address this, I added a lightweight MLOps decision step before deployment. I implemented a simple logic gate that compares the F1-score of the new model against the production baseline and allows the pipeline to proceed only if the new model meets or exceeds the baseline performance

  2. Make sure Python 3.8 or higher is installed on your system.

Download or clone the project repository and navigate to the project directory.

(Optional) Create and activate a virtual environment:

python -m venv venv
venv\Scripts\activate


Install required dependencies (if applicable):

pip install -r requirements.txt


If no external libraries are required, this step can be skipped.

Run the deployment decision script:

python gate.py


The script compares the F1-score of the new model with the baseline model and determines whether the new model should be promoted for deployment.

  3. Any assumptions or limitations. 

  assuming there will a difffrence btween the performance of base line and new model 
  ## Assumptions

The baseline model represents the current production model and its F1-score is reliable.

The new model has already been trained and evaluated before running the deployment gate.

F1-score is considered the primary metric for comparing model performance.

Model evaluation is performed on the same dataset or a consistent validation strategy to ensure fair comparison.

  ## Limitations

The deployment decision is based only on F1-score and does not consider other metrics such as precision, recall, or latency.

Statistical significance testing is not included, so small performance differences may not always be meaningful.

The pipeline uses a simplified, rule-based decision logic and does not integrate with a full model registry or CI/CD system.

Post-deployment monitoring and automatic rollback mechanisms are not implemented.


## Reflection 

I improved my workflow by using ChatGPT as a coding assistant, which helped me move faster by reducing the time spent on syntax. It was especially useful for validating small implementation details and confirming the best options. In some cases, the assistance suggested more complex solutions than necessary, which I intentionally avoided to keep the workflow simple and complete the assignment on time. I treated the assistant as support, not as the source of ideas or design.

Of course, documentation was where the assistant truly came to the rescue. It helped me finish the implementation and then organize and present it in a descriptive, professional, and well-structured manner.
