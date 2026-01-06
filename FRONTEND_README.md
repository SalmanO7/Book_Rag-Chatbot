# Chatbot Frontend

This is the frontend for the Chatbot RAG Integration for Docusaurus Book.

## Overview

The frontend provides a React-based chatbot interface that integrates with the Docusaurus book. It allows users to ask questions about the book content and receive answers generated using RAG (Retrieval-Augmented Generation).

## Tech Stack

- **Framework**: React
- **Styling**: CSS
- **Integration**: Docusaurus

## Components

The chatbot interface consists of the following components:

- `src/components/Chatbot/Chatbot.jsx` - Main chatbot component
- `src/components/Chatbot/ChatWindow.jsx` - Chat message display
- `src/components/Chatbot/ChatInput.jsx` - Input for user messages
- `src/components/Chatbot/Chatbot.css` - Styling for the chatbot
- `src/theme/ChatbotContainer.jsx` - Integration with Docusaurus theme

## Features

- Responsive design that works on mobile, tablet, and desktop
- Collapsible chat window to save space
- Real-time chat history display
- Loading indicators for processing
- Accessibility features
- Keyboard navigation support

## Integration

The chatbot is integrated into the Docusaurus book through the theme system. The `ChatbotContainer` component can be added to the layout to make the chatbot available on all pages.

## API Integration

The frontend communicates with the backend API to send user queries and receive responses. It handles API failures gracefully and provides appropriate user feedback.

## Styling

The chatbot uses CSS for styling with responsive design principles. It adapts to different screen sizes and follows accessibility best practices.

## Deployment

The frontend is deployed on Vercel as part of the Docusaurus book. The build process includes the chatbot components as part of the overall site.