export default {
  app: {
    name: 'Phishing Email Recognition Game'
  },
  common: {
    confirm: 'Confirm',
    cancel: 'Cancel',
    submit: 'Submit',
    save: 'Save',
    delete: 'Delete',
    edit: 'Edit',
    back: 'Back',
    loading: 'Loading...',
    success: 'Success',
    error: 'Error',
    warning: 'Warning',
    submitLevelError: 'Failed to submit level. Please try again later.'
  },
  auth: {
    login: 'Login',
    register: 'Register',
    logout: 'Logout',
    username: 'Username',
    password: 'Password',
    email: 'Email',
    confirmPassword: 'Confirm Password',
    forgotPassword: 'Forgot Password?',
    loginSuccess: 'Login Successful',
    registerSuccess: 'Registration Successful, automatically logged in',
    registerFailed: 'Registration failed. Please try again later.',
    logoutSuccess: 'Logout Successful',
    confirmLogout: 'Are you sure you want to logout?',
    noAccount: 'Already have an account?',
    registerNow: 'Register Now',
    enterUsername: 'Enter your username',
    enterPassword: 'Enter your password',
    usernameRequired: 'Username is required',
    passwordRequired: 'Password is required',
    emailRequired: 'Email is required',
    emailInvalid: 'Please enter a valid email address',
    confirmPasswordRequired: 'Please confirm your password',
    passwordsDoNotMatch: 'Passwords do not match',
    usernameLength: 'Username must be 3-20 characters',
    passwordLength: 'Password must be 6-20 characters',
    loginFailed: 'Login failed. Please try again later.'
  },
  game: {
    start: 'Start Game',
    level: 'Level',
    score: 'Score',
    nextLevel: 'Next Level',
    restartLevel: 'Restart Level',
    completeLevel: 'Complete Level',
    exitGame: 'Exit Game',
    inbox: 'Inbox',
    trash: 'Trash',
    markAsPhishing: 'Mark as Phishing',
    returnToInbox: 'Return to Inbox',
    summary: 'View Summary'
  },
  email: {
    sender: 'Sender',
    recipient: 'To',
    subject: 'Subject',
    content: 'Content',
    receivedTime: 'Received Time',
    phishingClue: 'Phishing Clue',
    isPhishing: 'Is Phishing'
  },
  admin: {
    dashboard: 'Dashboard',
    users: 'User Management',
    levels: 'Level Management',
    emails: 'Email Management',
    statistics: 'Statistics',
    createLevel: 'Create Level',
    editLevel: 'Edit Level',
    createEmail: 'Create Email',
    editEmail: 'Edit Email'
  },
  levelResult: {
    title: 'Level Result',
    score: 'Score',
    correct: 'Correct',
    incorrect: 'Incorrect',
    trickSummary: 'Trick Summary',
    challengeCompleted: 'Challenge Completed!',
    levelCompleted: 'Level Completed',
    correctAnswers: 'Correct answers:',
    accuracy: 'Accuracy',
    detailedResults: 'Detailed Results',
    emailId: 'Email ID',
    judgementCorrect: 'Your judgement was correct.',
    judgementIncorrect: 'Your judgement was incorrect.',
    actuallyPhishing: 'This was actually a phishing email.',
    actuallyLegitimate: 'This was actually a legitimate email.',
    hint: 'Hint',
    backToLevels: 'Back to Levels',
    nextLevel: 'Next Level',
    viewSummary: 'View Summary'
  },
  navbar: {
    language: 'Language',
    chinese: 'Chinese',
    english: 'English'
  },
  start: {
    title: 'Eagle Eye - Phishing Email Challenge',
    subtitle: 'Improve your cybersecurity awareness and learn to identify phishing emails',
    description1: 'In this era filled with cyber threats, phishing emails are one of the most common forms of cyber attacks. Through this game, you will learn how to identify various types of phishing emails and protect yourself from online scams.',
    description2: 'The game rules are simple: Read emails and determine if they are phishing emails. If you believe it is a phishing email, drag it to the trash bin; if it is a legitimate email, keep it in your inbox.',
    startChallenge: 'Start Challenge',
    startButton: 'Start Challenge',
    imageAlt: 'Phishing email illustration'
  },
  levelSelect: {
    title: 'Select Challenge Level',
    noLevels: 'No levels available',
    startChallenge: 'Start Challenge',
    fetchError: 'Failed to fetch levels. Please try again later.',
    levels: {
      1: {
        name: 'Beginner Challenge',
        description: 'Learn to identify phishing emails with obvious traits.'
      },
      2: {
        name: 'Intermediate Challenge',
        description: 'Identify better disguised phishing emails.'
      },
      3: {
        name: 'Advanced Challenge',
        description: 'Face phishing emails that are highly sophisticated.'
      },
      4: {
        name: 'Expert Challenge',
        description: 'Identify top-tier, nearly indistinguishable phishing attacks.'
      },
      5: {
        name: 'Social Media Phishing Challenge',
        description: 'Identify phishing attacks targeting social media and popular apps.'
      }
    }
  },
  gameplay: {
    taskPrompt: 'Game Task',
    operationTip: 'Operation Tips',
    dragTip: 'You can drag emails to the trash bin, or click on an email and use the delete button to move suspicious emails to the trash',
    dragTipTrash: 'You can drag emails to the inbox, or click on an email and use the restore button to recover emails to your inbox',
    exitHint: 'Click to exit',
    completeHint: 'Complete judgments',
    tutorial: {
      title: 'Email Drag Function',
      description1: 'In this game, you can drag suspicious emails to the trash bin, or recover deleted emails back to your inbox.',
      description2: 'Please try clicking and dragging emails to the corresponding folder.',
      dontShowAgain: "Don't show again",
      iKnow: 'Got it'
    },
    sidebar: {
      currentUser: 'Current User',
      favorites: 'Favorites',
      folders: 'Folders',
      starred: 'Starred',
      sent: 'Sent',
      drafts: 'Drafts',
      archive: 'Archive',
      dropZone: 'Drop Zone'
    },
    emailActions: {
      refresh: 'Refresh',
      sort: 'Sort',
      more: 'More Actions',
      reply: 'Reply',
      forward: 'Forward',
      restore: 'Restore Email',
      delete: 'Move to Trash',
      clickToRestore: 'Click to Restore',
      clickToDelete: 'Click to Delete'
    },
    emailDates: {
      today: 'Today',
      yesterday: 'Yesterday',
      monday: 'Monday',
      tuesday: 'Tuesday',
      june12: 'June 12',
      june10: 'June 10'
    },
    me: 'Me',
    selectEmailToView: 'Select an email to view content',
    emptyInbox: 'Inbox is empty',
    emptyTrash: 'Trash is empty',
    confirmExit: 'Are you sure you want to exit the current game? Your progress will not be saved.',
    confirmSubmit: 'Are you sure you want to submit your judgment for this level?',
    fetchLevelError: 'Failed to fetch level data. Please try again later.',
    allEmailsMessage: 'Please make sure all emails have been judged (moved to trash or kept in inbox)',
    submitSuccess: 'Successfully submitted your judgment',
    emailMovedToTrash: 'Email moved to trash',
    emailRestored: 'Email restored to inbox',
    selectEmailWarning: 'Please select an email first',
    markAsPhishingConfirm: 'Are you sure you want to mark the selected email as phishing? It will be moved to the trash.',
    markAsPhishingTitle: 'Mark as Phishing',
    toolbar: {
      home: 'Home',
      view: 'View',
      help: 'Help',
      newEmail: 'New Email',
      archive: 'Archive'
    }
  }
} 