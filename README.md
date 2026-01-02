# LUNG_CANCER ESTIMATION TOOL
#### Video Demo:

https://youtu.be/eMK67FUQIco

#### Description:

This project was designed to estimate lung cancer risk factors based on user-provided health and exposure information. It uses data-informed, rule-based logic to produce an estimated risk level, not a medical diagnosis. The primary goal of the project is to raise awareness of known lung cancer risk factors and demonstrate the use of data analysis, web development, and ethical decision-making in software design.

The dataset used for this project was obtained from Kaggle (lung_cancer_dataset.csv), which had a high usability rating and contained multiple potential lung cancer risk factors. During preprocessing, several columns were removed. The alcohol_consumption column was dropped due to a high proportion of missing values (approximately 17,000 entries), which would have significantly reduced the reliability of any conclusions drawn from it. The copd_diagnosis column was excluded for ethical reasons, as this project is not intended to function as a diagnostic tool and should not infer medical conditions. The gender column was also removed from the analytical model because sufficient evidence was not found within the dataset to justify its inclusion in risk scoring. These exclusions were made to improve the overall validity and ethical integrity of the project.

Due to the removal of these variables and the use of a rule-based modelling approach, this project is not a diagnostic system. It relies on estimates and correlations and is intended solely for educational and awareness purposes. Multiple warning labels were placed throughout the website to ensure users do not misinterpret the results as medical advice.

The modelling approach chosen for this project was a rule-based scoring system. Machine learning techniques were considered but ultimately deemed out of scope given the programmer’s experience level and the educational focus of the project. Instead, correlations between each remaining metric and lung cancer diagnosis were calculated using pandas. These correlations were used to inform the relative weights assigned to each risk factor. This approach allowed the project to remain transparent and interpretable while still being grounded in data analysis.

Users interact with the system by submitting a form containing information aligned with the metrics present in the dataset. The submitted data is stored in a database table. Categorical responses such as “Yes,” “High,” “Medium,” and “No” were converted into numerical values to enable scoring. “Yes” and “High” were assigned a value of 1, “Medium” a value of 0.5, and “No,” “Low,” and “Unsure” a value of 0. The “Unsure” option was included only for radon exposure, as this is not commonly known by most individuals. A value of 0 was assigned to this option because, while radon is a known risk factor, typical exposure levels for most people are relatively low.

The numerical values derived from user input are summed and compared against the total possible weighted score, which was calculated using the correlations obtained during data analysis. Quartiles were used to classify the resulting score into risk categories. This method was chosen for its simplicity and interpretability, making it suitable for a non-diagnostic estimation tool.

Several assumptions are made within this system, including that users have some awareness of their asbestos or radon exposure. The exclusion of certain columns may slightly limit accuracy; however, this trade-off was made deliberately to maintain ethical boundaries. This project does not claim medical accuracy and should not be used for diagnosis under any circumstances.

Code Attribution and Reuse

Several components of this project were adapted from CS50 Finance, with proper attribution:

The login_required and apology functions were reused, with minor stylistic modifications to the apology function.

The conditional logic in layout.html was inspired by CS50 Finance’s layout structure.

The login, register, and logout routes were adapted from CS50 examples.

CS50’s SQL helper functions and database configuration were used.

Use of AI Tools

AI tools were used strictly for learning, clarification, and debugging purposes. Specifically:

Assistance with HTML syntax for displaying local images

Inspiration for CSS animation used in displaying results

Interpreting error messages during development

Understanding programming languages, statistical concepts, and ethical considerations

All final implementation decisions and code integration were performed by the programmer.

Programmer-Created Components

All HTML page layouts, including layout.html, were created by the programmer. Conditional rendering was implemented to display warning messages on specific pages using boolean variables passed to templates. The questions page consists of a form with required fields to ensure complete user input before submission.

The calculation logic forms the core of the application. The dataset was loaded into a pandas DataFrame, unnecessary columns were removed, and categorical values were converted to numerical equivalents. Correlations with lung cancer diagnosis were calculated and stored globally.

In the estimates route, age and pack-year calculations were performed using normalized values. Form inputs were processed using conditionals and helper functions to convert categorical answers into numerical scores. These scores were weighted and stored in a health information table linked to the user ID. A history table was also populated with timestamps to track prior submissions.

The results route retrieves relevant data using SQL queries, calculates total scores, and assigns risk categories based on quartiles. The insights and history routes display general information and user history respectively.

Thanks to CS50, pandas, Python, and VS Code for making this project possible.
LinkedIn: https://www.linkedin.com/in/destiny-irimagha-976675363

