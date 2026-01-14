I have decided to start with at least the getting started of all the services because I have never heard of these. So we start with CLoudTrail.
CloudTrail records everything happening in an AWS account: actions by users, actions by IAM roles (automated tasks), actions by the AWS services themselves. These actions can take place in the AWS management console (web interface, the AWS CLI, or the AWS SDKs, and APIs). We can take it that CloudTrail records the 5 Ws, and becomes crucial in auditing, investigations and compliance checks. Monitoring the account in mulitple region, multiple account setups we could detect sus activity using CT Insights. 
3 tpes of events: Managemnt, Data, Insight. In practise- CT is used to record event history, trails (continuous recording of events), insights, CT lake. In the free tier, the 90-day history of managemtn events is mantainea dn first rail is delivered to s3. CloudTrail Lake usafe comes in the paid tier. 
![alt text](image.png): this is crazy. 
What I can only say about these is that they are helpful links: 
CT service webpage
API referneces
AWS CLI reference
CloudFormation reference
AWS SDK reference
AWS Security Blogs etc