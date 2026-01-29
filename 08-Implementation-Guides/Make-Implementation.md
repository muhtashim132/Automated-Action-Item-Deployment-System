# Make.com Implementation Guide
## Step-by-Step Automated Action-Item Deployment System

---

## 1. Prerequisites

### Required Accounts
- ✅ Make.com account (Pro plan recommended: $29/month)
- ✅ Fireflies.ai account with API access
- ✅ Zoho Sprints account with API permissions
- ✅ OpenAI API account (for GPT-4 access)
- ✅ Slack workspace (for notifications)

### Required Information
- Fireflies API key and webhook secret
- Zoho Sprints API OAuth tokens
- OpenAI API key
- Zoho project IDs for each department
- Slack webhook URLs or bot token

---

## 2. Architecture Overview in Make.com

```
SCENARIO: "Meeting Action Item Deployer"

├─ Module 1: Webhooks (Trigger)
│  └─ Custom Webhook
│     └─ Receives Fireflies meeting.completed event
│
├─ Module 2: JSON Parser
│  └─ Parse incoming webhook payload
│
├─ Module 3: Filter
│  └─ Check: action_items array is not empty
│
├─ Module 4: Iterator
│  └─ Loop through each action item
│  │
│  ├─ Module 5: Text Parser
│  │  └─ Clean and structure action item text
│  │
│  ├─ Module 6: HTTP (Context Enrichment)
│  │  └─ Extract context from transcript
│  │
│  ├─ Module 7: Router (Classification Branch)
│  │  ├─ Path A: Rule-Based Classification
│  │  │  └─ Module 8: JavaScript (Rule Logic)
│  │  └─ Path B: AI Classification
│  │     └─ Module 9: OpenAI (GPT-4 API)
│  │
│  ├─ Module 10: Aggregator
│  │  └─ Combine rule-based + AI results
│  │
│  ├─ Module 11: JavaScript (Confidence Scoring)
│  │  └─ Calculate final classification
│  │
│  ├─ Module 12: Router (Deployment Decision)
│  │  ├─ Path 1: High Confidence (≥80%)
│  │  │  └─ Direct to Zoho deployment
│  │  ├─ Path 2: Medium Confidence (60-79%)
│  │  │  └─ Validation check → Zoho
│  │  └─ Path 3: Low Confidence (<60%)
│  │     └─ Review queue
│  │
│  ├─ Module 13: Tools (Task Structuring)
│  │  └─ Build complete task object
│  │
│  └─ Module 14: Zoho Sprints
│     └─ Create task in appropriate board
│
└─ Module 15: Slack (Notification)
   └─ Send notification to department channel
```

---

## 3. Detailed Module Configuration

### Module 1: Custom Webhook (Trigger)

**Setup**:
1. In Make.com, create new scenario
2. Add "Webhooks" → "Custom webhook" as first module
3. Create new webhook
4. Copy webhook URL (e.g., `https://hook.us1.make.com/abc123xyz`)

**Configure in Fireflies**:
1. Go to Fireflies Settings → Integrations → Webhooks
2. Add new webhook:
   - URL: [Make.com webhook URL]
   - Events: `meeting.completed`
   - Secret: [Generate random string for verification]

**Webhook Structure Received**:
```json
{
  "event": "meeting.completed",
  "meeting_id": "mtg_abc123",
  "title": "Weekly Product Sync",
  "date": "2026-01-29T14:30:00Z",
  "duration": 45,
  "participants": [
    {"name": "John Doe", "email": "john@company.com"}
  ],
  "transcript": "Full transcript text...",
  "transcript_url": "https://fireflies.ai/view/mtg_abc123",
  "action_items": [
    {
      "text": "John to send updated mockups by Friday",
      "assignee": "John",
      "timestamp": "00:14:32"
    }
  ],
  "summary": "Meeting summary..."
}
```

---

### Module 2: JSON Parser

**Configuration**:
- Module: Tools → Parse JSON
- JSON string: `{{1.data}}`
- Data structure: Specify expected Fireflies payload structure

**Output Variables**:
- `meeting_id`
- `title`
- `action_items[]`
- `transcript`
- `participants[]`

---

### Module 3: Filter (Check for Action Items)

**Configuration**:
- Module: Flow Control → Filter
- Condition: `{{2.action_items}}` Length Greater than `0`

This prevents the scenario from continuing if no action items exist.

---

### Module 4: Iterator

**Configuration**:
- Module: Flow Control → Iterator
- Array: `{{2.action_items}}`

This loops through each action item individually.

---

### Module 5: Text Parser - Clean Action Item

**Configuration**:
- Module: Tools → Set multiple variables
- Variables:
  ```
  raw_text = {{4.text}}
  cleaned_text = {{replace(replace({{4.text}}; "um "; ""); "like "; "")}}
  assignee = {{4.assignee}}
  timestamp = {{4.timestamp}}
  ```

**Advanced Cleaning** (optional JavaScript module):
```javascript
const rawText = input.text;

// Remove filler words
let cleaned = rawText
  .replace(/\b(um|uh|like|you know|so)\b/gi, '')
  .replace(/\s+/g, ' ') // Multiple spaces → single space
  .trim();

// Remove assignee from action text if present
if (input.assignee) {
  const namePattern = new RegExp(`^${input.assignee}\\s+(to|needs to|should)\\s+`, 'i');
  cleaned = cleaned.replace(namePattern, '');
}

output = {
  raw_text: rawText,
  cleaned_text: cleaned,
  assignee: input.assignee || null,
  timestamp: input.timestamp
};
```

---

### Module 6: HTTP - Extract Context from Transcript

**Configuration**:
- Module: HTTP → Make a request
- URL: Internal function or JavaScript module
- Method: POST (to custom endpoint if needed)

**Alternative: JavaScript Module**:
```javascript
const transcript = input.full_transcript;
const actionItemText = input.cleaned_text;
const timestamp = input.timestamp;

// Find action item in transcript
const transcriptLower = transcript.toLowerCase();
const actionLower = actionItemText.toLowerCase();

// Simple context extraction (2-3 sentences around the action item)
function extractContext(fullText, searchTerm, windowSize = 200) {
  const index = fullText.toLowerCase().indexOf(searchTerm.toLowerCase());
  
  if (index === -1) return '';
  
  const start = Math.max(0, index - windowSize);
  const end = Math.min(fullText.length, index + searchTerm.length + windowSize);
  
  return fullText.substring(start, end).trim();
}

const context = extractContext(transcript, actionItemText);

output = {
  context_excerpt: context,
  context_length: context.length
};
```

---

### Module 7: Router - Classification Branch

**Configuration**:
- Module: Flow Control → Router
- Routes:
  - Route 1: Always run (rule-based path)
  - Route 2: Always run (AI path)

Both paths run in parallel.

---

### Module 8: JavaScript - Rule-Based Classification

**Configuration**:
- Module: Tools → Run JavaScript code

**Code**:
```javascript
// Department keyword dictionaries
const keywords = {
  design: {
    high: ['mockup', 'mockups', 'prototype', 'wireframe', 'UI', 'UX', 'design system', 'figma', 'sketch'],
    medium: ['layout', 'interface', 'graphics', 'visual', 'design'],
    verbs: ['design', 'redesign', 'sketch', 'prototype', 'visualize']
  },
  procurement: {
    high: ['purchase order', 'PO', 'vendor', 'supplier', 'RFP', 'RFQ', 'quote', 'procurement'],
    medium: ['order', 'purchase', 'buy', 'cost', 'price', 'negotiate'],
    verbs: ['order', 'purchase', 'procure', 'source', 'negotiate']
  },
  production: {
    high: ['manufacturing', 'production', 'assembly', 'quality control', 'QC', 'inventory', 'warehouse', 'SKU'],
    medium: ['produce', 'build', 'manufacture', 'ship', 'package', 'quality'],
    verbs: ['manufacture', 'produce', 'assemble', 'test', 'inspect', 'package', 'ship']
  }
};

// Input variables
const text = input.cleaned_text.toLowerCase();
const context = input.context_excerpt.toLowerCase();
const meetingTitle = input.meeting_title.toLowerCase();
const fullText = `${text} ${context} ${meetingTitle}`;

// Score each department
const scores = { design: 0, procurement: 0, production: 0 };

for (const [dept, kw] of Object.entries(keywords)) {
  // High confidence keywords: +3 each
  kw.high.forEach(keyword => {
    if (fullText.includes(keyword)) scores[dept] += 3;
  });
  
  // Medium confidence keywords: +1 each
  kw.medium.forEach(keyword => {
    if (fullText.includes(keyword)) scores[dept] += 1;
  });
  
  // Action verbs in actual text: +2 each
  kw.verbs.forEach(verb => {
    if (text.includes(verb)) scores[dept] += 2;
  });
}

// Find highest score
const maxScore = Math.max(...Object.values(scores));
const classification = Object.keys(scores).find(d => scores[d] === maxScore);

// Calculate confidence
const secondHighest = Math.max(...Object.values(scores).filter(s => s !== maxScore));
const scoreGap = maxScore - secondHighest;

let confidence = 0;
if (maxScore === 0) confidence = 0;
else if (scoreGap >= 10) confidence = 0.90;
else if (scoreGap >= 7) confidence = 0.85;
else if (scoreGap >= 5) confidence = 0.75;
else if (scoreGap >= 3) confidence = 0.65;
else confidence = 0.55;

output = {
  department: classification || null,
  confidence: confidence,
  scores: scores,
  method: 'rule-based',
  max_score: maxScore,
  score_gap: scoreGap
};
```

---

### Module 9: OpenAI - AI Classification

**Configuration**:
- Module: OpenAI → Create a completion
- Model: `gpt-4-turbo-preview`
- Temperature: `0.1`
- Max tokens: `300`

**System Prompt**:
```
You are a department classification expert. Classify the action item into one of: Design, Procurement, or Production.

Design: UI/UX, mockups, prototypes, visual design, graphics
Procurement: Vendor management, purchasing, sourcing, quotes, contracts
Production: Manufacturing, QC, inventory, warehouse, fulfillment

Respond with JSON only:
{
  "department": "Design|Procurement|Production",
  "confidence": 0.0-1.0,
  "reasoning": "brief explanation"
}
```

**User Prompt**:
```
Action Item: "{{5.cleaned_text}}"
Context: "{{6.context_excerpt}}"
Meeting: "{{2.title}}"

Classify this action item.
```

**Parse OpenAI Response**:
Add a JSON parser module after OpenAI:
- Module: Tools → Parse JSON
- JSON string: `{{9.choices[1].message.content}}`

Output: `department`, `confidence`, `reasoning`

---

### Module 10: Aggregator

**Configuration**:
- Module: Flow Control → Aggregator
- Source module: Router (Module 7)
- Aggregated fields:
  - Rule-based result: `{{8.*}}`
  - AI result: `{{10.*}}`

---

### Module 11: JavaScript - Confidence Scoring & Final Decision

**Code**:
```javascript
const ruleResult = {
  department: input.rule_department,
  confidence: input.rule_confidence || 0
};

const aiResult = {
  department: input.ai_department,
  confidence: input.ai_confidence || 0
};

// Scenario 1: Both agree
if (ruleResult.department === aiResult.department && 
    ruleResult.department !== null) {
  
  const avgConf = (ruleResult.confidence + aiResult.confidence) / 2;
  const finalConf = Math.min(0.98, avgConf + 0.15);
  
  output = {
    department: aiResult.department,
    confidence: finalConf,
    method: 'hybrid-agreement',
    route: finalConf >= 0.80 ? 'direct' : 'validation'
  };
}
// Scenario 2: AI high confidence
else if (aiResult.confidence >= 0.85) {
  output = {
    department: aiResult.department,
    confidence: aiResult.confidence,
    method: 'ai-primary',
    route: 'direct'
  };
}
// Scenario 3: Rule-based high, AI low
else if (ruleResult.confidence >= 0.80 && aiResult.confidence < 0.70) {
  output = {
    department: ruleResult.department,
    confidence: Math.min(ruleResult.confidence, 0.75),
    method: 'rule-primary',
    route: 'validation'
  };
}
// Scenario 4: Low confidence
else {
  const best = aiResult.confidence >= ruleResult.confidence ? aiResult : ruleResult;
  output = {
    department: best.department || 'Design',
    confidence: best.confidence,
    method: 'low-confidence',
    route: 'review-queue'
  };
}
```

---

### Module 12: Router - Deployment Decision

**Configuration**:
- Module: Flow Control → Router
- Routes:
  - Route 1 (High Confidence): `{{11.route}}` Equal to `direct`
  - Route 2 (Medium Confidence): `{{11.route}}` Equal to `validation`
  - Route 3 (Low Confidence): `{{11.route}}` Equal to `review-queue`

---

### Module 13: Tools - Build Task Object

**Configuration** (for High/Medium confidence paths):
- Module: Tools → Set multiple variables

**Variables**:
```javascript
task_title = {{5.cleaned_text}}

task_description = From {{2.title}} ({{formatDate(2.date; "MMM DD, YYYY")}}):

**Action Required:**
{{5.cleaned_text}}

**Context:**
{{6.context_excerpt}}

**Meeting Details:**
- Meeting: {{2.title}}
- Date: {{2.date}}
- Duration: {{2.duration}} minutes
- Participants: {{join(2.participants[].name; ", ")}}

**References:**
- [Full Transcript]({{2.transcript_url}})
- Timestamp: {{5.timestamp}}

task_department = {{11.department}}

task_priority = {{if(contains(lower(5.cleaned_text); "urgent"); "High"; "Medium")}}

task_due_date = {{addDays(now; 7)}} // Default 1 week

task_tags = meeting-generated,{{replace(lower(2.title); " "; "-")}}

task_confidence = {{11.confidence}}

task_method = {{11.method}}
```

---

### Module 14: Zoho Sprints - Create Task

**Configuration**:
- Module: Zoho Sprints → Create an Item
- Connection: Set up OAuth connection to Zoho
- Project ID: Use Router to select based on department
  ```
  {{if(11.department = "Design"; "PRJ_DESIGN_001"; 
     if(11.department = "Procurement"; "PRJ_PROC_001"; 
        "PRJ_PROD_001"))}}
  ```
- Item Name: `{{13.task_title}}`
- Description: `{{13.task_description}}`
- Priority: `{{13.task_priority}}`
- Due Date: `{{13.task_due_date}}`
- Status: `Backlog`
- Tags: `{{13.task_tags}}`

**Custom Fields** (if Zoho supports):
- `source_meeting_id`: `{{2.meeting_id}}`
- `classification_confidence`: `{{13.task_confidence}}`
- `auto_generated`: `true`

---

### Module 15: Slack - Send Notification

**Configuration**:
- Module: Slack → Create a message
- Channel: Use Router based on department
  ```
  {{if(11.department = "Design"; "#design-kanban"; 
     if(11.department = "Procurement"; "#procurement-kanban"; 
        "#production-kanban"))}}
  ```

**Message**:
```
📋 *New Task from Meeting*

*{{13.task_title}}*

From: {{2.title}}
Priority: {{13.task_priority}}
Due: {{formatDate(13.task_due_date; "MMM DD, YYYY")}}

<{{14.item_url}}|View in Zoho Sprints>
```

---

### Additional Module: Review Queue Handler (Low Confidence Path)

**Configuration**:
- Module: Google Sheets → Add a row (or Airtable, database, etc.)
- Spreadsheet: "Action Item Review Queue"
- Values:
  - Meeting: `{{2.title}}`
  - Action Item: `{{5.cleaned_text}}`
  - Suggested Dept: `{{11.department}}`
  - Confidence: `{{11.confidence}}`
  - Rule Result: `{{8.department}}`
  - AI Result: `{{10.department}}`
  - Transcript Link: `{{2.transcript_url}}`
  - Timestamp: `{{5.timestamp}}`
  - Status: `Pending Review`

**Notification** (Slack):
```
⚠️ *Action Item Needs Review*

*Action:* {{5.cleaned_text}}
*Meeting:* {{2.title}}
*Suggested:* {{11.department}} ({{round(11.confidence * 100)}}% confidence)

[Review Queue Dashboard] | [Transcript]({{2.transcript_url}})
```

---

## 4. Error Handling

### Add Error Handler to Zoho Module

**Configuration**:
- Right-click Module 14 (Zoho) → Add error handler
- Route: Break
- Add module: Retry
  - Number of retries: `3`
  - Interval: `2` seconds

**After Retries Exhausted**:
- Add module: Google Sheets → Add a row
- Spreadsheet: "Error Queue"
- Values:
  - Task Title: `{{13.task_title}}`
  - Department: `{{13.task_department}}`
  - Error: `{{14.error.message}}`
  - Timestamp: `{{now}}`

- Add module: Slack → Send message
- Channel: `#automation-errors`
- Message:
  ```
  🚨 *Task Deployment Failed*
  
  Task: {{13.task_title}}
  Department: {{13.task_department}}
  Error: {{14.error.message}}
  
  Task has been added to error queue for manual deployment.
  ```

---

## 5. Testing the Scenario

### Test Data

Create a test webhook payload:
```json
{
  "event": "meeting.completed",
  "meeting_id": "test_001",
  "title": "Design Team Weekly",
  "date": "2026-01-29T14:30:00Z",
  "duration": 45,
  "participants": [
    {"name": "Test User", "email": "test@company.com"}
  ],
  "transcript": "We discussed the new homepage redesign. The mockups need to be updated with the new color scheme.",
  "transcript_url": "https://fireflies.ai/view/test_001",
  "action_items": [
    {
      "text": "Send updated homepage mockups by Friday",
      "assignee": "Designer",
      "timestamp": "00:15:30"
    }
  ],
  "summary": "Discussed homepage redesign."
}
```

### Testing Steps

1. **Manual Trigger**: In Make.com, click "Run once" → Manually paste test JSON
2. **Verify Each Module**: Check output of each module
3. **Expected Results**:
   - Rule-based: Design (high confidence)
   - AI: Design (high confidence)
   - Final: Design, confidence ~0.95, route: direct
   - Zoho task created in Design board
   - Slack notification sent to #design-kanban

4. **Test Edge Cases**:
   - No action items (should stop at Filter)
   - Ambiguous item (should route to review queue)
   - Multi-department item (test decomposition if implemented)

---

## 6. Optimization Tips

### Performance
- **Parallel Processing**: Router module allows rule-based and AI to run simultaneously
- **Caching**: Store common data (project IDs, channel mappings) in variables
- **Conditional Execution**: Use filters to skip unnecessary modules

### Cost Optimization
- **AI Usage**: Only call OpenAI for items rule-based can't handle confidently
  - Add filter before Module 9: `{{8.confidence}}` Less than `0.75`
  - Saves API costs for obvious cases

### Reliability
- **Scenario Settings**:
  - Maximum number of cycles: `100` (for large meetings)
  - Sequential processing: `OFF` (allow parallel)
  - Auto-commit: `ON`
- **Scheduling**: Set scenario to run every 5 minutes as backup (in case webhook fails)

---

## 7. Monitoring & Maintenance

### Make.com Dashboard

**Key Metrics to Monitor**:
- Successful executions vs. errors
- Average execution time
- Data transfer (to avoid plan limits)

**Alerts**:
- Set up email alerts for scenario errors
- Monitor error rate (should be < 1%)

### Weekly Review

- Check review queue in Google Sheets
- Analyze misclassified items
- Update keyword dictionaries in Module 8
- Adjust confidence thresholds if needed

---

## 8. Deployment Checklist

Before going live:

- [ ] All API connections tested and working
- [ ] Webhook URL configured in Fireflies
- [ ] Zoho project IDs verified for all 3 departments
- [ ] Slack channels created and webhook URLs configured
- [ ] Test data processed successfully (5+ test cases)
- [ ] Edge cases tested (no action items, low confidence, etc.)
- [ ] Error handlers in place
- [ ] Review queue dashboard created
- [ ] Team training completed
- [ ] Monitoring dashboard set up
- [ ] Backup/recovery plan documented

---

## 9. Go-Live Plan

### Week 1: Pilot
- Enable for 1-2 specific meeting types only
- Monitor closely
- Gather team feedback
- Adjust thresholds

### Week 2-3: Gradual Rollout
- Expand to more meetings
- Continue monitoring and tuning

### Week 4: Full Production
- Enable for all meetings
- Switch to passive monitoring
- Establish weekly review cadence

---

## 10. Troubleshooting

### Common Issues

**Issue**: Tasks not being created
- Check: Webhook delivery in Fireflies
- Check: Make.com execution history
- Verify: Zoho API connection still valid

**Issue**: All items going to review queue
- Check: OpenAI API key valid and has credits
- Check: Confidence thresholds not too high
- Verify: Rule-based keywords still relevant

**Issue**: Wrong department classification
- Analyze: Check specific item details
- Update: Keyword dictionaries if pattern found
- Consider: Adjusting AI prompt for specific case

---

**Estimated Setup Time**: 4-6 hours for complete implementation and testing

**Next**: [Testing Scenarios](../10-Testing-Validation/Test-Scenarios.md) | [Scalability](../07-Scalability-Reliability/Scalability-Analysis.md)
