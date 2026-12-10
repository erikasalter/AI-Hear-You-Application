# General Information for this project

## Purpose

This application was developed for Carleton University's SCESOC Annual Hackathon Dev2.0. My team and I noticed that students with physical disabilities were not able to participate in lectures to the extent we did - and we sought to do something about it.

### The Idea

We wanted to make a device that would easily improve classroom accessibility, at the click of a button. 

#### Our goals:

1. Provide live transcriptions of the lecture material with the help of an LLM. Despite the University having installed some accessibility measures years ago, students speak in class, and it gets difficult for anyone to follow along, especially those who are hard of hearing and who have learning disabilities such as ADHD and Autism Spectrum Disorder.
2. Allow students to send in questions to their prof via their personal devices. We've met with many students with disabilities that have difficulties speaking clearly who end up never asking questions to avoid the trouble.
3. Give students the ability to virtually "raise their hand". We noticed that many students couldn't easily raise a hand; as a result, they would shout to get the instructor's attention or stop taking notes entirely while they waited for the instructor to take their question.


#### Initial Design: 

(Note: Carleton University already implemented a speaker system in their classrooms; thus, every room should already have a microphone)

- The application would run on a Raspberry Pi server. Each lecture hall registered for the accommodation would have its own server/device to run its own services.
- Students would be able to go to a website (for example (not a real link): www.carletonU-lecture-transcripts.ca) and go to their corresponding lecture webpage
- Instructors would easily be able to bring the device to class, plug it into a power source and an Audio IN, and start/stop that lecture with a push of a button
- Once the lecture is started, Students would be able to send in questions, virtually "raise their hand", and access a live transcription of the audio input from the Instructor's microphone.
- Instructors would be able to see their students' questions on a small screen connected to the Raspberry Pi
- When a Student "raises their hand", the Professor should see a notification on the screen of the Raspberry Pi, and it should play a sound.
- All students should be able to see the questions sent in during the lecture, and all data should reset when the lecture starts up again.

### What Worked, and What Didn't

(Note: the Flask Application design is heavily based on the Flask App Tutorial available on their website)

- The application was successfully deployed to the web. It can be visited at www.esalter.ca.
- Gunicorn ran the Flask App, Supervisor kept Gunicorn running, and Nginx connected the application to our domain. We used Cloudflare for DNS.
- Live transcriptions are working for <i>some</i> people while running the app locally. We are not sure why. We used whisper-quiet, an LLM based on OpenAI's Whisper.
- Everybody can raise their hand! We couldn't implement separate user roles in time, as we were all completely new to this.
- Some users can send in questions while running the app locally. We are not sure why it is not working for everyone, or why it doesn't work on the server.
- All GUI elements were handmade and are customized

### If We Had More Time...

If we had more time, we would add:

- custom user roles and separate GUIs for instructors and students.
- a way for instructors to delete questions from the list
- a summary feature that uses another LLM to summarize the transcript
- a lecture archive for students and instructors to access

## Demonstration Video

[Click here to watch a demonstration of the system as-is on YouTube](https://www.youtube.com/watch?v=3kBw7Kkp3iA)


## Local Installation Instructions - Windows

You need to have a virtual environment installed.

Run the following commands in your terminal in the 'website' folder (this folder). This will create the virtual environment/ folder 'virtualenv' and activate it, allowing you to install Flask. The application is made using Flask.

```powershell
py -m venv venv
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
venv\Scripts\Activate.ps1
python.exe -m pip install --upgrade pip
pip install Flask
pip install sounddevice
pip install scipy
pip install faster-whisper
flask --app application init-db
```

## To run the Flask application locally

```powershell
flask --app application run --debug
```

## Notes

This application should run on port 5000

If you are running this locally, web address: http://localhost:5000

# end
