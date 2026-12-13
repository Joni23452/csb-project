Installation instructions: 

0. You should have Python and Django installed. 
1. Clone the repository 
2. In your console, go to the directory csb-project/mysite 
3. Run the server with: 
'python3 manage.py runserver'
4. Go to 'http://127.0.0.1:8000/polls' in your browser to access the app. 

There is an admin user with the username “admin” and password “password”.


Instructions to apply the fixes:
 
FLAW 1 (Broken Access Control): 

Exact source link pinpointing flaw 1: https://github.com/Joni23452/csb-project/blob/main/mysite/polls/views.py#L41 

To apply the fix: 
1. Remove the multiline comment markers (""") from line 41 and line 45 to check if the user has access to create pinned polls. 


FLAW 2 (Cryptographic Failures): 

Exact source link pinpointing flaw 2: https://github.com/Joni23452/csb-project/blob/main/mysite/mysite/settings.py#L159 

To apply the fix: 
1. Remove the multiline comment markers (""") from line 159 and line 173 to add the modified PASSWORD_HASHERS 
2.Comment out the old PASSWORD_HASHERS block between lines 150 and 157. 

 
FLAW 3 (Injection): 

Exact source link pinpointing flaw 3: 

https://github.com/Joni23452/csb-project/blob/main/mysite/polls/views.py#L59 

https://github.com/Joni23452/csb-project/blob/main/mysite/polls/views.py#L68 

To apply the fix: 
1. Remove the multiline comment markers (""") from line 59 and line 65 to overwrite the vulnerable sql command with the safe one. 
2. Comment out the old execute command at line 67. 
3. Remove the multiline comment markers (""") from line 68 and line 70 to add the new execute command.  


FLAW 4 (Identification and Authentication Failures): 

Exact source link pinpointing flaw 4: https://github.com/Joni23452/csb-project/blob/main/mysite/mysite/settings.py#L92 

To apply the fix: 
1. Comment out the line 90 to remove the empty list of AUTH_PASSWORD_VALIDATORS. 
2. Remove the multiline comment markers (""") from line 92 and line 107 to add the default validators.


FLAW 5 (Security Logging and Monitoring Failures): 

Exact source link pinpointing flaw 5: https://github.com/Joni23452/csb-project/blob/main/mysite/polls/views.py#L18 

To apply the fix: 
1. Remove the multiline comment markers (“””) from line 18 and line 25 to send failed login attempts to the logger. 
