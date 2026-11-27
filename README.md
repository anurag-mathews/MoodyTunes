# MoodyTunes

# Introduction
MoodyTunes helps you find music to match your mood. Choose how you're feeling and discover songs that fit the moment.

Visit: https://moodytunes.pythonanywhere.com/

Note: Site may be down if we forget to renew expiration date.


# Local Deployment

## Create a virtual environment
```
py -3 -m venv .venv
```

## Activate the environment
```
.venv\Scripts\activate
```

## Install Modules
When inside the environment, install required modules.

```
pip3 install -r requirements.txt
```

## Start Server
Start the server with:
```
flask run
```
or
```
flask run --debug
```
for easy debugging.

# Online Deployment
## PythonAnywhere

### Initial Deployment
Begin by logging into your PythonAnywhere account and opening a bash terminal.

Generate an SSH Key with:
```
ssh-keygen
```
When prompted with default ssh key location hit enter.
Feel free to hit enter twice more to skip through the passphrase.

Print the ssh key to terminal with:
```
cat .ssh/id_rsa.pub
```
Then, copy the entire ssh key which should look something like (ellipses covering extended ssh):
```
ssh-rsa A...y0= MoodyTunes@green-liveconsole4
```
Next, open github.
Go to profile picture in top right > settings > SSH and GPG Keys and create add the new SSH Key.
After clicking new key, paste the key into the text box, select Authentication Key, and give it a title.
Then click Add SSH Key.

Congrats you have connected PythonAnywhere to your Github Account!

Now to clone your repository, go to your repository on github. Click Code > SSH and copy the url.

Go back to your terminal and enter:
```
git clone git@github.com:anurag-mathews/MoodyTunes.git
```
When prompted to connect, type yes.

Go back to the main PythonAnywhere screen and go to the Web tab and click Add a new web app.
Click Next, select Flask from the options, select your version of Python.
Replace the path with the path to your main App.py. Hit next.

You must manually replace your App.py with the one from Github and PythonAnywhere writes over it.

Make sure to add your .env file to the /home/MoodyTunes/MoodyTunes folder:
```
API_KEY = '...'
CLIENT_ID = "..."
CLIENT_SECRET = "..."
```

Return to your terminal and enter:
```
cd cd MoodyTunes/ &&
pip3 install -r requirements.txt
```

Now that your modules are installed, you can visit the Web tab, reload the site, and visit the page.

### For future updates.
To update your project for new changes to github run the following.
Open your bash console and enter:
```
cd /home/MoodyTunes/MoodyTunes
git pull
```
