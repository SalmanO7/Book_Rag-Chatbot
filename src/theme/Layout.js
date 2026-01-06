import React from 'react';
import {useLocation} from '@docusaurus/router';
import ChatbotContainer from '@theme/ChatbotContainer';

// Default layout from Docusaurus
import DefaultLayout from '@theme-original/Layout';

export default function Layout(props) {
  const location = useLocation();

  // Don't show chatbot on certain pages (optional)
  const hideChatbot = location.pathname.includes('/page-to-exclude');

  return (
    <DefaultLayout {...props}>
      {props.children}
      {!hideChatbot && <ChatbotContainer />}
    </DefaultLayout>
  );
}