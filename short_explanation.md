# Short Explanation

## Why was this window type chosen?

A 2-minute tumbling window was selected because the objective of this project is to monitor patients' heart rates over fixed and non-overlapping time intervals. Tumbling windows provide a clear summary of patient conditions within each monitoring period and make it easier to compare consecutive time windows. This approach is particularly suitable for detecting sustained abnormal heart rates rather than reacting to individual measurements or short-lived fluctuations. Since the assignment scenario specifically focuses on identifying elevated heart rates across consecutive monitoring periods, a 2-minute tumbling window was an appropriate choice.

## Where does the pipeline require state?

State is required when determining whether a patient's average heart rate remains above the threshold in two consecutive windows. To make this decision, the pipeline must retain information about the patient's previous high-heart-rate window and compare it with the current window. Without maintaining this information, the system would only be able to detect a high heart rate within a single window and would not be able to identify sustained abnormal conditions across multiple windows. Therefore, state is necessary for implementing the consecutive-window alert logic used in this project.
