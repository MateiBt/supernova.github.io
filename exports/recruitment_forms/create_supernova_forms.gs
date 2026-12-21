/**
 * Supernova Guide — Team Recruitment & Community Suggestions Google Forms Builder
 * ===============================================================================
 * Creates BOTH live Google Forms and their linked response Google Sheets in one click:
 *   1. Supernova Guide — Team Application (Marketing & Observational)
 *      - 5-section branching form (About You -> Marketing / Observational / Both -> Phase 2 Interview)
 *      - Applications Open: 20 December – 31 December 2026
 *      - Phase 2 Interviews: 5 – 9 January 2027 (10-minute team chemistry chat)
 *   2. Supernova Guide — Anonymous Community Suggestions
 *      - Strictly anonymous (no email collection, no login limit)
 *
 * HOW TO RUN (30 seconds):
 *   1. Go to https://script.google.com and click "New project".
 *   2. Delete any boilerplate in Code.gs and paste this entire file.
 *   3. Save (Ctrl/Cmd+S), select `createAllSupernovaForms` in the toolbar, and click "Run".
 *   4. Authorize Google Forms & Google Sheets permissions once when prompted.
 *   5. Copy the printed Published URLs, Edit URLs, and Sheet URLs from the Execution Log.
 */

/**
 * Top-level entry point: creates both Supernova Guide forms and linked Spreadsheets,
 * logs all public/edit/sheet URLs cleanly, and returns a summary object.
 */
function createAllSupernovaForms() {
  const teamApplication = createTeamApplicationForm();
  const communitySuggestions = createAnonymousSuggestionsForm();

  const summaryLines = [
    '',
    '======================================================================',
    '  SUPERNOVA GUIDE — GOOGLE FORMS CREATED SUCCESSFULLY',
    '======================================================================',
    '',
    '1) TEAM APPLICATION FORM (Marketing & Observational)',
    '   Public URL (share):  ' + teamApplication.publishedUrl,
    '   Short URL:           ' + teamApplication.shortUrl,
    '   Edit URL (admin):    ' + teamApplication.editUrl,
    '   Responses Sheet:     ' + teamApplication.sheetUrl,
    '',
    '2) ANONYMOUS COMMUNITY SUGGESTIONS FORM',
    '   Public URL (share):  ' + communitySuggestions.publishedUrl,
    '   Short URL:           ' + communitySuggestions.shortUrl,
    '   Edit URL (admin):    ' + communitySuggestions.editUrl,
    '   Responses Sheet:     ' + communitySuggestions.sheetUrl,
    '',
    'Next step: Open each Edit URL once to verify responder access is set to',
    '"Anyone with the link" (and click Publish if prompted), then paste the',
    'Public URLs into your link-in-bio, Instagram caption, and Discord post.',
    '======================================================================',
    ''
  ];

  Logger.log(summaryLines.join('\n'));

  return {
    teamApplication: teamApplication,
    communitySuggestions: communitySuggestions
  };
}

/**
 * Helper to publish newly created forms on Google Forms (2025/2026 publishing model)
 * and safely shorten the public URL when supported.
 *
 * @param {GoogleAppsScript.Forms.Form} form
 * @return {{publishedUrl: string, shortUrl: string, editUrl: string}}
 */
function finalizeAndPublishForm_(form) {
  form.setAcceptingResponses(true);

  if (typeof form.setPublished === 'function') {
    try {
      form.setPublished(true);
    } catch (err) {
      Logger.log(
        'Note: Auto-publish skipped for "' +
          form.getTitle() +
          '" (' +
          err.message +
          '). Open the Edit URL and click "Publish" once.'
      );
    }
  }

  const publishedUrl = form.getPublishedUrl();
  let shortUrl = publishedUrl;
  try {
    shortUrl = form.shortenFormUrl(publishedUrl);
  } catch (err) {
    // Fallback cleanly to the standard published URL if shortening is unavailable
    shortUrl = publishedUrl;
  }

  return {
    publishedUrl: publishedUrl,
    shortUrl: shortUrl,
    editUrl: form.getEditUrl()
  };
}

/**
 * Creates Form 1: Supernova Guide — Team Application (Marketing & Observational)
 * with conditional section branching and a linked Google Sheet.
 */
function createTeamApplicationForm() {
  const formTitle = 'Supernova Guide — Team Application (Marketing & Observational)';
  const form = FormApp.create(formTitle);

  form
    .setTitle(formTitle)
    .setDescription(
      [
        "We're expanding the Supernova Guide team and looking for two new team members to help grow our student-led astronomy community:",
        '',
        '• Role 01 — Marketing Team: Canva, video creation, and growing @supernovaguide across Instagram, YouTube, TikTok, and beyond.',
        '• Role 02 — Observational Team: Astrophotography, IOAA observational astronomy, launching "MOTD — Map of the Day", and building a new night-sky section on supernovaguide.com.',
        '',
        'Timeline:',
        '• Applications Open: 20 December – 31 December 2026',
        '• Phase 2 (10-minute team chemistry interviews for shortlisted applicants): 5 – 9 January 2027',
        '',
        'Your email is collected solely so we can follow up on your application. You can edit your responses at any time before 31 December 2026.'
      ].join('\n')
    )
    .setCollectEmail(true)
    .setProgressBar(true)
    .setAllowResponseEdits(true)
    .setLimitOneResponsePerUser(false)
    .setShowLinkToRespondAgain(false)
    .setPublishingSummary(false)
    .setConfirmationMessage(
      [
        'Thank you for applying to join the Supernova Guide team!',
        '',
        'Applications are open through 31 December 2026, and you may edit your submission anytime until then.',
        'We will review every application carefully and reach out to shortlisted applicants via Discord / email for Phase 2 — a short, relaxed 10-minute team chemistry interview between 5 – 9 January 2027.',
        '',
        'Clear skies :)',
        '— The Supernova Guide Team (supernovaguide.com)'
      ].join('\n')
    );

  // ---------------------------------------------------------------------------
  // SECTION 1: About You (Page 1)
  // ---------------------------------------------------------------------------
  form
    .addSectionHeaderItem()
    .setTitle('Section 1 — About You')
    .setHelpText(
      'Tell us a bit about yourself and select which role you are applying for. The next section will adapt based on your choice.'
    );

  form
    .addTextItem()
    .setTitle('Full Name (or Preferred Name)')
    .setRequired(true);

  form
    .addTextItem()
    .setTitle('Age & Grade / Year of Study')
    .setHelpText('Example: 17, 11th Grade (or 1st-year Physics undergrad)')
    .setRequired(true);

  form
    .addTextItem()
    .setTitle('Country & Time Zone')
    .setHelpText('Example: Romania (UTC+2) or India (UTC+5:30)')
    .setRequired(true);

  form
    .addTextItem()
    .setTitle('Discord Username')
    .setHelpText('Our primary way of coordinating and scheduling Phase 2 interviews.')
    .setRequired(true);

  form
    .addTextItem()
    .setTitle('Supernova Guide Account Username (Optional)')
    .setHelpText('Leave blank if you do not have an account on supernovaguide.com yet.')
    .setRequired(false);

  form
    .addParagraphTextItem()
    .setTitle('Tell us a little about yourself')
    .setHelpText(
      'Your background in astronomy, hobbies, student clubs, or anything you would like the team to know.'
    )
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle('Why do you want to be part of the Supernova Guide team?')
    .setRequired(true);

  form
    .addMultipleChoiceItem()
    .setTitle('Weekly time availability')
    .setChoiceValues(['1–3h', '3–5h', '5–8h', '8+h'])
    .setRequired(true);

  // Branching selector: choices are bound below once all PageBreakItems exist.
  const roleSelectorItem = form
    .addMultipleChoiceItem()
    .setTitle('Which role are you applying for?')
    .setHelpText('You will be routed directly to the questions for your chosen role.')
    .setRequired(true);

  // ---------------------------------------------------------------------------
  // SECTION 2: Marketing Team Branch
  // ---------------------------------------------------------------------------
  const secMarketing = form
    .addPageBreakItem()
    .setTitle('Section 2 — Marketing Team')
    .setHelpText(
      'We are looking for someone comfortable with Canva and video creation tools to help grow @supernovaguide across Instagram, YouTube, TikTok, and beyond.'
    );

  form
    .addCheckboxItem()
    .setTitle('Which design & video creation tools do you use?')
    .setChoiceValues([
      'Canva',
      'CapCut',
      'Premiere Pro / After Effects',
      'DaVinci Resolve',
      'Figma / Photoshop',
      'Blender / Motion Graphics'
    ])
    .showOtherOption(true)
    .setRequired(true);

  form
    .addCheckboxItem()
    .setTitle('Which platforms are you most comfortable creating for or growing?')
    .setChoiceValues([
      'Instagram',
      'YouTube',
      'TikTok',
      'Discord / Community Outreach'
    ])
    .showOtherOption(true)
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle('Previous experience related to marketing, Canva, or video creation')
    .setHelpText(
      'Share any pages, school clubs, astronomy accounts, personal projects, or content series you have worked on.'
    )
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle('Portfolio / previous work links')
    .setHelpText(
      'Paste links to Canva designs, Instagram Reels, TikToks, YouTube videos, or a Google Drive folder (please make sure sharing permissions are open to view).'
    )
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle('Pitch 1 short post or video idea for @supernovaguide')
    .setHelpText(
      'Keep it authentic and concrete — e.g., a 30-second Reel on a daily problem, a carousel topic, or a competition highlight.'
    )
    .setRequired(true);

  // ---------------------------------------------------------------------------
  // SECTION 3: Observational Team Branch
  // ---------------------------------------------------------------------------
  const secObservational = form
    .addPageBreakItem()
    .setTitle('Section 3 — Observational Team')
    .setHelpText(
      'We are looking for someone experienced in astrophotography and/or the observational part of IOAA to help launch "MOTD — Map of the Day" and manage a new night-sky section on supernovaguide.com.'
    );

  form
    .addParagraphTextItem()
    .setTitle(
      'Experience in astrophotography and/or the observational part of IOAA (or national Olympiads)'
    )
    .setHelpText(
      'Tell us about your sky-chart / blind-map familiarity, telescope sessions, competitions, or astrophotography background.'
    )
    .setRequired(true);

  form
    .addCheckboxItem()
    .setTitle('Which observational gear & software have you used?')
    .setChoiceValues([
      'Stellarium / Star Charts / Blind Maps',
      'Telescope / Equatorial Mount',
      'DSLR / Astro Camera',
      'Siril',
      'PixInsight / Astro Pixel Processor',
      'DeepSkyStacker / AutoStakkert'
    ])
    .showOtherOption(true)
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle(
      'Ideas for implementing "MOTD — Map of the Day" and managing a new night-sky section on supernovaguide.com'
    )
    .setHelpText(
      'What kinds of sky maps, deep-sky challenges, naked-eye/binocular observing guides, or interactive features would students enjoy most?'
    )
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle('Links to astrophotography, star charts, or observational work (Optional)')
    .setHelpText(
      'Optional — AstroBin, Instagram, Google Drive, GitHub, or any sky notes/guides you have created.'
    )
    .setRequired(false);

  // ---------------------------------------------------------------------------
  // SECTION 4: Both Roles Branch
  // ---------------------------------------------------------------------------
  const secBoth = form
    .addPageBreakItem()
    .setTitle('Section 4 — Both Roles (Marketing & Observational)')
    .setHelpText(
      'Awesome — tell us concisely about your experience on both sides so we can see where you fit best.'
    );

  form
    .addParagraphTextItem()
    .setTitle('Marketing, Canva, and video creation experience (tools, platforms & projects)')
    .setHelpText(
      'Mention the tools (e.g., Canva, CapCut, Premiere, DaVinci) and platforms (Instagram, YouTube, TikTok) you are most comfortable with.'
    )
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle('Marketing portfolio / previous work links')
    .setHelpText(
      'Links to Canva designs, Reels, TikToks, YouTube videos, or a viewable Drive folder.'
    )
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle(
      'Observational astronomy, astrophotography, and/or IOAA observational experience'
    )
    .setHelpText(
      'Include any gear/software you use (Stellarium, telescopes, DSLR/astro camera, Siril, PixInsight, etc.) and optional links to observational work.'
    )
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle(
      'Pitch 1 idea for @supernovaguide social media and/or "MOTD — Map of the Day"'
    )
    .setHelpText(
      'Feel free to pitch an idea for one or both tracks — whatever excites you most.'
    )
    .setRequired(true);

  // ---------------------------------------------------------------------------
  // SECTION 5: Phase 2 — 10-Minute Team Chemistry Interview (5–9 January 2027)
  // ---------------------------------------------------------------------------
  const secInterview = form
    .addPageBreakItem()
    .setTitle('Section 5 — Phase 2: 10-Minute Team Chemistry Interview (5–9 January 2027)')
    .setHelpText(
      'Shortlisted applicants will be invited to a short, relaxed 10-minute chat between 5 and 9 January 2027 so we can check team chemistry and get to know you better.'
    );

  form
    .addCheckboxItem()
    .setTitle('Which days are you generally available for a 10-minute chat? (5–9 January 2027)')
    .setChoiceValues([
      'Tuesday, 5 Jan 2027',
      'Wednesday, 6 Jan 2027',
      'Thursday, 7 Jan 2027',
      'Friday, 8 Jan 2027',
      'Saturday, 9 Jan 2027'
    ])
    .setRequired(true);

  form
    .addTextItem()
    .setTitle('Preferred time window (please include your time zone or UTC)')
    .setHelpText('Example: 16:00–20:00 UTC or 18:00–21:00 EET (UTC+2)')
    .setRequired(true);

  form
    .addMultipleChoiceItem()
    .setTitle('Preferred interview platform')
    .setChoiceValues(['Discord', 'Google Meet', 'Either'])
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle("Anything else you'd like us to know? (Optional)")
    .setHelpText('Questions for our team, links, or any scheduling notes.')
    .setRequired(false);

  // ---------------------------------------------------------------------------
  // CONDITIONAL BRANCHING & SECTION ROUTING
  // Note: In Google Apps Script, PageBreakItem.setGoToPage(target) sets where
  // the form jumps AFTER completing the section BEFORE that PageBreakItem:
  //   - secObservational sits immediately after Section 2 (Marketing) -> jump to Section 5
  //   - secBoth sits immediately after Section 3 (Observational)      -> jump to Section 5
  //   - secInterview sits immediately after Section 4 (Both)          -> continue to Section 5
  // ---------------------------------------------------------------------------
  roleSelectorItem.setChoices([
    roleSelectorItem.createChoice('Marketing Team', secMarketing),
    roleSelectorItem.createChoice('Observational Team', secObservational),
    roleSelectorItem.createChoice('Both Roles', secBoth)
  ]);

  secObservational.setGoToPage(secInterview);
  secBoth.setGoToPage(secInterview);
  secInterview.setGoToPage(FormApp.PageNavigationType.CONTINUE);

  // Attach dedicated Google Sheet for responses
  const sheet = SpreadsheetApp.create('Supernova Guide — Team Application Responses');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, sheet.getId());

  const urls = finalizeAndPublishForm_(form);
  return {
    title: formTitle,
    formId: form.getId(),
    publishedUrl: urls.publishedUrl,
    shortUrl: urls.shortUrl,
    editUrl: urls.editUrl,
    sheetId: sheet.getId(),
    sheetUrl: sheet.getUrl()
  };
}

/**
 * Creates Form 2: Supernova Guide — Anonymous Community Suggestions
 * Strictly anonymous (collectEmail = false, limitOneResponsePerUser = false)
 * with a linked Google Sheet.
 */
function createAnonymousSuggestionsForm() {
  const formTitle = 'Supernova Guide — Anonymous Community Suggestions';
  const form = FormApp.create(formTitle);

  form
    .setTitle(formTitle)
    .setDescription(
      [
        'Have an idea for supernovaguide.com, MOTD, POTD/POTW, our competitions, or our astronomy outreach?',
        '',
        'This form is strictly anonymous — we do NOT collect your email address and you do NOT need to sign in.',
        'Every suggestion is read by the Supernova Guide team.'
      ].join('\n')
    )
    .setCollectEmail(false)
    .setLimitOneResponsePerUser(false)
    .setAllowResponseEdits(false)
    .setProgressBar(false)
    .setShowLinkToRespondAgain(true)
    .setPublishingSummary(false)
    .setConfirmationMessage(
      'Thank you for sharing your idea with the Supernova Guide community! Feel free to submit another suggestion anytime. Clear skies :)'
    );

  form
    .addMultipleChoiceItem()
    .setTitle('Category')
    .setChoiceValues([
      'Website Features & Tools',
      'Observational Section & MOTD',
      'POTD / POTW / Archives',
      'Competitions',
      'Instagram / YouTube / TikTok',
      'Discord Community',
      'Bug Report / Errata',
      'General Astronomy Outreach / Other'
    ])
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle('Your suggestion or idea')
    .setHelpText('Be as brief or detailed as you like — honest feedback is always welcome.')
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle('How would this help students or the community? (Optional)')
    .setRequired(false);

  form
    .addTextItem()
    .setTitle('Discord username (Optional — leave blank to stay anonymous)')
    .setHelpText(
      'ONLY fill this in if you want our team to follow up with you about this suggestion. Leave blank to remain 100% anonymous.'
    )
    .setRequired(false);

  // Attach dedicated Google Sheet for responses
  const sheet = SpreadsheetApp.create('Supernova Guide — Anonymous Suggestions Responses');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, sheet.getId());

  const urls = finalizeAndPublishForm_(form);
  return {
    title: formTitle,
    formId: form.getId(),
    publishedUrl: urls.publishedUrl,
    shortUrl: urls.shortUrl,
    editUrl: urls.editUrl,
    sheetId: sheet.getId(),
    sheetUrl: sheet.getUrl()
  };
}
