import React, { useEffect } from 'react';
import Chatbot from '../components/Chatbot/Chatbot';

const ChatbotContainer = () => {
  useEffect(() => {
    // Any initialization logic for the chatbot
    console.log('Chatbot loaded');
  }, []);

  return <Chatbot />;
};

export default ChatbotContainer;