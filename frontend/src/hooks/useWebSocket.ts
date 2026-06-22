import { useEffect } from 'react';

export const useWebSocket = (url: string, onMessage: (data: any) => void) => {
  useEffect(() => {
    const ws = new WebSocket(url);
    ws.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        onMessage(data);
      } catch (err) {
        console.error("Failed to parse websocket message", err);
      }
    };
    return () => ws.close();
  }, [url, onMessage]);
};
