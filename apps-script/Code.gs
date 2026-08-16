/**
 * Saturnine fan signup — Google Apps Script Web App.
 *
 * Setup: see README.md "Fan signup / Google Sheet setup" for the full
 * step-by-step. Short version:
 *   1. Create a Google Sheet, add header row: Name | Email | Submitted At
 *   2. Extensions > Apps Script, paste this file in as Code.gs
 *   3. Deploy > New deployment > Web app
 *        Execute as: Me
 *        Who has access: Anyone
 *   4. Copy the Web app URL into SIGNUP_ENDPOINT in js/main.js
 */

function doPost(e) {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();

  var data = {};
  try {
    data = JSON.parse(e.postData.contents);
  } catch (err) {
    return ContentService
      .createTextOutput(JSON.stringify({ ok: false, error: "bad payload" }))
      .setMimeType(ContentService.MimeType.JSON);
  }

  var name = (data.name || "").toString().trim();
  var email = (data.email || "").toString().trim();
  var submittedAt = data.submittedAt || new Date().toISOString();

  if (!name || !email) {
    return ContentService
      .createTextOutput(JSON.stringify({ ok: false, error: "missing fields" }))
      .setMimeType(ContentService.MimeType.JSON);
  }

  sheet.appendRow([name, email, submittedAt]);

  return ContentService
    .createTextOutput(JSON.stringify({ ok: true }))
    .setMimeType(ContentService.MimeType.JSON);
}
