# Vision-Based Gesture Recognition System

## Overview
A real-time gesture recognition system that enables touchless control of computer functions using a webcam.

## Problem
Traditional computer interaction relies on physical input devices such as a mouse and keyboard. In certain environments, such as presentations, accessibility applications, or touchless interfaces, alternative interaction methods are needed.

## Solution
This project uses computer vision and hand landmark detection to translate human hand gestures into system commands.

## Features
- Real-time hand tracking
- Cursor control using open palm gesture
- Pinch gesture for mouse click
- Scroll control using finger gestures
- Volume control using thumb gestures
- Smooth cursor movement

## Technologies Used
- Python
- OpenCV
- MediaPipe
- NumPy
- PyAutoGUI

## Applications
- Touchless computer interfaces
- Accessibility tools
- Smart environments
- Gesture-based control systems

## Future Improvements
This project can be extended in several ways:

- Add gesture-based presentation controls (next slide / previous slide)
- Train a machine learning model for custom gesture recognition
- Add multi-hand gesture detection
- Implement gesture mode switching for different interaction contexts
- Improve gesture stability using temporal filtering
- Deploy as a web application using WebRTC