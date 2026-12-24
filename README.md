<h2> AI Face Analyzer Bot</h2>
<p>An interactive Telegram Bot powered by Computer Vision that provides real-time facial analysis, including Age Estimation and Aesthetic/Beauty Scoring.</p>
<h2> Overview</h2>
<p>This project bridges the gap between complex Deep Learning models and everyday users. By leveraging advanced Convolutional Neural Networks (CNNs), the bot analyzes uploaded photos to estimate age and provide a “beauty score” based on facial symmetry and features, all through a seamless Telegram interface.
The model categorizes facial aesthetics into 5 distinct levels (Unattractive , Plain , Good , Hot , Goddess)</p>
<h2>Key Features</h2>
<p> <b>Age Estimation: </b> Predicts the approximate age of the subject 

<b>Aesthetic Analysis :</b> Evaluates facial attractiveness/beauty scores using deep feature extraction.
Real-time Interaction: Instant processing and response via Telegram Bot API

<b>Image Processing Pipeline:</b> Automated face detection, cropping, and normalization before inference.</p>

<h2>Note</h2>
<p>This bot is intended for entertainment purposes only. Age estimation is an approximation and may be inaccurate due to lighting, angles, or makeup. The aesthetic scoring is based on algorithmic patterns and does not reflect real-world human value</p>

<h2>How to run</h2>
<p><b>Setup :</b>
clone the repository - create venv and activate - install dependency from requirements.txt</p>
<p><b>Create a telegram bot :</b>
create a telegram bot via BotFather and store its token in the BOT_TOKEN variable within root/app/telegram_bot_handler.py </p>
<p><b>Run :</b>
run python file : root/app/telegram_bot_handler.py</p>

<img src="results/image2.png" alt="Description" width="400">
<img src="results/image1.png" alt="Description" width="400">
<img src="results/image3.png" alt="Description" width="400">