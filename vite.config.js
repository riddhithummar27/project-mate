import { defineConfig } from 'vite';
import { resolve } from 'path';

export default defineConfig({
  build: {
    rollupOptions: {
      input: {'command-hub': 'command-hub.html', 'emergency-sos': 'emergency-sos.html', 'index': 'index.html', 'journey': 'journey.html', 'landing': 'landing.html', 'notifications': 'notifications.html', 'overview': 'overview.html', 'profile': 'profile.html', 'raw1': 'raw1.html', 'raw2': 'raw2.html', 'raw3': 'raw3.html', 'signup': 'signup.html', 'squad-chat': 'squad-chat.html', 'task-constellation': 'task-constellation.html', 'team-orbit': 'team-orbit.html'}
    }
  }
});
