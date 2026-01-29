# Edge Case Catalog
## Comprehensive Handling of Real-World Scenarios

---

## 1. Introduction

This document catalogs all identified edge cases in the automated action-item deployment system and provides specific, actionable resolution strategies for each. Edge case handling is critical for system reliability and user trust.

**Philosophy**: Every edge case should have a defined path—no action item is ever lost or ignored.

---

## 2. Classification: Edge Case Types

### Type A: Ambiguous Classification
Action items where department ownership is unclear or contentious

### Type B: Multi-Department Dependencies
Action items that involve multiple departments

### Type C: Data Quality Issues
Missing, incomplete, or malformed action items

### Type D: Process Exceptions
Items that don't fit standard workflow patterns

### Type E: System Failures
Technical failures requiring graceful degradation

---

## 3. Type A: Ambiguous Classification

### Edge Case A1: No Clear Department Match

**Description**: Action item contains no department-specific keywords

**Example**:
```
Action Item: "Schedule a follow-up meeting next week"
Context: "We need to circle back on this topic"
Classification: No matches
```

**Impact**: Cannot determine department ownership

**Resolution Strategy**:

1. **Detection**:
   ```javascript
   if (ruleBasedResult.confidence === 0 && aiResult.confidence < 0.60) {
     // Trigger Edge Case A1 handler
   }
   ```

2. **Automated Handling**:
   - Extract meeting participants' primary departments
   - Route to majority department OR meeting organizer's department
   - Set priority to "Low" (not urgent if not specific)
   - Flag with tag: "ambiguous-classification"

3. **Notification**:
   ```
   Slack → #automation-review
   "⚠️ Ambiguous action item routed to [Department] based on meeting context.
   Please review and reassign if needed."
   ```

4. **Manual Override Path**:
   - Item appears in review dashboard
   - Coordinator can reassign within 24 hours
   - System learns from reassignment

**Example Resolution**:
```json
{
  "action": "route_to_meeting_organizer_department",
  "department": "Design",
  "reasoning": "Meeting organized by Design team lead",
  "confidence": 0.45,
  "tags": ["ambiguous-classification", "requires-review"],
  "notification_sent": true
}
```

---

### Edge Case A2: Conflicting Classification Signals

**Description**: Different indicators point to different departments

**Example**:
```
Action Item: "Create prototypes for vendor samples"
Conflict: "Create prototypes" → Design
          "vendor samples" → Procurement
```

**Impact**: Rule-based and AI classifiers disagree

**Resolution Strategy**:

1. **Detection**:
   ```javascript
   if (ruleBasedResult.department !== aiResult.department &&
       both have moderate confidence (0.60-0.79)) {
     // Edge Case A2
   }
   ```

2. **Disambiguation Logic**:
   - Analyze action verb: "Create" → Design leads
   - Check object of verb: "prototypes" → Design artifact
   - Decision: Design is PRIMARY, Procurement is stakeholder

3. **Dual Notification** (if appropriate):
   - Deploy to Design board
   - Notify Procurement channel: "FYI: Related to vendor samples"
   - Add tag: "cross-functional-coordination"

**Example Resolution**:
```json
{
  "primary_department": "Design",
  "stakeholder_departments": ["Procurement"],
  "reasoning": "Design creates deliverable, Procurement is recipient",
  "confidence": 0.75,
  "notification_strategy": "primary_plus_stakeholders"
}
```

---

### Edge Case A3: Generic Administrative Tasks

**Description**: Administrative tasks that could apply to any department

**Examples**:
- "Update the status spreadsheet"
- "Send calendar invite for next meeting"
- "Upload documents to shared drive"

**Impact**: No specific department ownership

**Resolution Strategy**:

1. **Detection**:
   Check for administrative keywords: "schedule", "update", "calendar", "invite", "document"

2. **Special Handling**:
   - Create "General/Administrative" pseudo-department
   - OR route to meeting organizer
   - Set low priority
   - Add tag: "administrative-task"

3. **Alternative**: Don't create task, send summary email instead
   ```
   "The following administrative items were discussed:
   - Update status spreadsheet
   
   Please complete at your discretion."
   ```

**Configuration Option**:
```javascript
const config = {
  administrative_task_handling: 'route_to_organizer', // or 'skip' or 'general_board'
  administrative_keywords: ['schedule', 'update calendar', 'send invite', ...]
};
```

---

## 4. Type B: Multi-Department Dependencies

### Edge Case B1: Sequential Multi-Department Tasks

**Description**: Task requires multiple departments in sequence

**Example**:
```
Action Item: "Design new packaging, get vendor quotes, and start production"
Departments: Design → Procurement → Production (sequential)
```

**Impact**: Single action item spans multiple departments

**Resolution Strategy**:

1. **Detection**:
   - AI identifies multiple department mentions
   - Sequential indicators: "then", "after", "once complete"

2. **Task Decomposition**:
   ```javascript
   function decomposeMultiDepartmentTask(actionItem) {
     const subtasks = [
       {
         title: "Design new packaging",
         department: "Design",
         priority: "High",
         sequence: 1
       },
       {
         title: "Get vendor quotes for new packaging",
         department: "Procurement",
         priority: "High",
         sequence: 2,
         depends_on: "task_1"
       },
       {
         title: "Start production with new packaging",
         department: "Production",
         priority: "High",
         sequence: 3,
         depends_on: "task_2"
       }
     ];
     
     return subtasks;
   }
   ```

3. **Zoho Implementation**:
   - Create separate tasks in each board
   - Link tasks with dependencies (if Zoho Sprints supports)
   - Add tag: "multi-dept-sequence"
   - Include cross-references in descriptions

4. **Notification**:
   ```
   Design Channel: "Task 1 of 3: Design new packaging (blocks Procurement task)"
   Procurement Channel: "Task 2 of 3: Get quotes (depends on Design completing their task)"
   Production Channel: "Task 3 of 3: Start production (depends on Procurement)"
   ```

---

### Edge Case B2: Parallel Multi-Department Tasks

**Description**: Task requires multiple departments working simultaneously

**Example**:
```
Action Item: "Design and Procurement to align on packaging materials by next Friday"
Departments: Design + Procurement (parallel collaboration)
```

**Resolution Strategy**:

1. **Detection**:
   - Keywords: "and", "both", "collaborate", "align"
   - Multiple departments mentioned with equal weight

2. **Dual Task Creation**:
   ```javascript
   const tasks = [
     {
       title: "Align on packaging materials (Design)",
       department: "Design",
       description: "Collaborate with Procurement on material selection...",
       tags: ["cross-functional", "collaboration-required"],
       linked_task_id: "task_procurement_123"
     },
     {
       title: "Align on packaging materials (Procurement)",
       department: "Procurement",
       description: "Collaborate with Design on material selection...",
       tags: ["cross-functional", "collaboration-required"],
       linked_task_id: "task_design_123"
     }
   ];
   ```

3. **Coordination**:
   - Both teams see the task in their boards
   - Shared due date
   - Slack notification to both channels + thread for coordination

**Benefits**:
- Clear visibility in both boards
- Each team can prioritize independently
- No ambiguity about ownership

---

### Edge Case B3: Unclear Primary Department

**Description**: Genuinely unclear which department should lead

**Example**:
```
Action Item: "Investigate quality issues with product finish"
Could be: Design (aesthetic issue) OR Production (quality control issue)
```

**Resolution Strategy**:

1. **Additional Context Analysis**:
   - Check meeting title: "Production Quality Review" → Production
   - Check participants: Majority from which department?
   - Check historical: Who handled similar issues?

2. **If Still Unclear - Default Hierarchy**:
   ```javascript
   const defaultOwnershipHierarchy = {
     'quality issue': 'Production',
     'design issue': 'Design',
     'vendor issue': 'Procurement',
     'customer feedback': 'Design' // can be configured
   };
   ```

3. **Transparent Uncertainty Communication**:
   ```
   Task Description:
   "⚠️ Note: Department assignment has moderate confidence (68%).
   This could also involve: [Alternative Departments]
   Please coordinate if needed."
   ```

---

## 5. Type C: Data Quality Issues

### Edge Case C1: Malformed Action Items

**Description**: Action item text is incomplete or nonsensical

**Examples**:
- "John to..."
- "Need to... [audio unclear]"
- "???"

**Impact**: Cannot create meaningful task

**Resolution Strategy**:

1. **Detection**:
   ```javascript
   function isActionItemValid(item) {
     if (item.text.length < 10) return false;
     if (item.text.includes('...') && item.text.length < 20) return false;
     if (item.text.match(/^(um|uh|so)\s+/i)) return false;
     return true;
   }
   ```

2. **Handling**:
   - Skip task creation
   - Send notification with context:
   ```
   "Incomplete action item detected:
   Raw text: 'John to...'
   Meeting: Weekly Sync
   Timestamp: 14:32
   [Link to transcript at timestamp]
   
   Please review and create task manually if needed."
   ```

3. **Logging**:
   - Track malformed item rate
   - If > 5% of items from specific meetings → alert admin
   - Might indicate Fireflies configuration issue

---

### Edge Case C2: Missing Deadline

**Description**: Action item has no explicit or inferable deadline

**Example**:
```
Action Item: "Update the website content"
Context: No timeline mentioned
```

**Resolution Strategy**:

1. **Default Deadline Logic**:
   ```javascript
   function inferDeadline(actionItem) {
     // Priority 1: Explicit date mentioned
     if (actionItem.deadline_extracted) return actionItem.deadline_extracted;
     
     // Priority 2: Meeting-based inference
     if (actionItem.meeting_title.includes('sprint planning')) {
       return getEndOfCurrentSprint();
     }
     
     // Priority 3: Urgency keywords
     if (hasUrgencyKeywords(actionItem.text)) {
       return addDays(today(), 2); // 2 days for urgent
     }
     
     // Priority 4: Default
     return addDays(today(), 7); // 1 week default
   }
   ```

2. **Transparency**:
   - Add note to task: "Deadline inferred (no specific date mentioned in meeting)"
   - Set priority to "Medium" (not urgent if no deadline stated)

3. **Follow-up**:
   - Optionally: Slack bot asks assignee for deadline
   - "This task has no explicit deadline. When should it be completed?"

---

### Edge Case C3: Missing Assignee

**Description**: No clear person responsible

**Example**:
```
Action Item: "Someone needs to review the contract"
Assignee: "Someone" (generic)
```

**Resolution Strategy**:

1. **Team-Level Assignment**:
   - Don't assign to individual
   - Deploy to department board
   - Let team decide ownership
   - This is actually the DEFAULT behavior

2. **Smart Inference** (optional):
   ```javascript
   function inferAssignee(actionItem) {
     // Check if anyone volunteered in context
     const volunteerPattern = /I('ll| will) (do|handle|take care of)/i;
     if (actionItem.context.match(volunteerPattern)) {
       // Extract speaker before that statement
       return extractSpeaker(actionItem.context, volunteerPattern);
     }
     
     // Check role-based hints
     if (actionItem.text.includes('designer')) {
       return findDesignerInMeeting(actionItem.participants);
     }
     
     // Default: No assignee
     return null;
   }
   ```

3. **Best Practice**: Leave unassigned, let team self-organize

---

## 6. Type D: Process Exceptions

### Edge Case D1: Meetings with Zero Actionable Items

**Description**: Meeting ends but no genuine action items generated

**Example**:
- Information-sharing meeting
- Brainstorming session
- Status update meeting

**Impact**: Webhook fires but no tasks to create

**Resolution Strategy**:

1. **Detection**:
   ```javascript
   if (actionItems.length === 0 || 
       allItemsAreInformational(actionItems)) {
     // Edge Case D1
   }
   ```

2. **Graceful Handling**:
   - Log: "Meeting completed with no action items"
   - Optional: Slack notification
   ```
   "Meeting 'Weekly Status Update' completed.
   No action items were identified.
   [View transcript] [View summary]"
   ```

3. **Metrics**:
   - Track percentage of meetings with no action items
   - Trend analysis: If increasing → meetings may be inefficient

**Configuration**:
```javascript
const config = {
  no_action_items_notification: true, // or false to skip
  no_action_items_channel: '#meeting-summaries'
};
```

---

### Edge Case D2: Discussion Points vs. Action Items

**Description**: Fireflies extracts discussion points as "action items" when they're not actionable

**Example**:
```
"Action Item": "We should consider redesigning the homepage"
Reality: This is a discussion point, not a committed action
```

**Impact**: Creates noise in task boards

**Resolution Strategy**:

1. **Filtering Logic**:
   ```javascript
   function isGenuineActionItem(item) {
     // Red flags for non-actionable items
     const discussionPhrases = [
       'we should consider',
       'maybe we could',
       'it would be nice',
       'we should think about',
       'let\'s discuss',
       'we need to decide'
     ];
     
     const itemLower = item.text.toLowerCase();
     
     for (const phrase of discussionPhrases) {
       if (itemLower.includes(phrase)) {
         // Likely a discussion point, not action item
         return {
           is_actionable: false,
           reason: `Contains discussion phrase: "${phrase}"`,
           suggested_action: 'skip_or_review'
         };
       }
     }
     
     // Check for concrete action verbs
     const actionVerbs = ['create', 'send', 'update', 'schedule', 'order', 'review', 'approve'];
     const hasActionVerb = actionVerbs.some(verb => itemLower.includes(verb));
     
     return {
       is_actionable: hasActionVerb,
       reason: hasActionVerb ? 'Contains action verb' : 'No action verb detected',
       suggested_action: hasActionVerb ? 'create_task' : 'review_queue'
     };
   }
   ```

2. **Two-Tier Processing**:
   - **Definite Action Items**: Direct to deployment
   - **Maybe Action Items**: Review queue or special "Discussion Items" board

3. **User Feedback**:
   - Teams can mark tasks as "Not actually actionable"
   - System learns patterns

---

### Edge Case D3: Duplicate Action Items

**Description**: Same action item mentioned multiple times in meeting

**Example**:
```
Timestamp 10:15: "John needs to send the mockups"
Timestamp 25:43: "So John, don't forget to send those mockups"
Fireflies extracts both as separate action items
```

**Impact**: Duplicate tasks created

**Resolution Strategy**:

1. **Duplicate Detection**:
   ```javascript
   function detectDuplicates(actionItems) {
     const duplicates = [];
     
     for (let i = 0; i < actionItems.length; i++) {
       for (let j = i + 1; j < actionItems.length; j++) {
         const similarity = calculateSimilarity(
           actionItems[i].cleaned_text,
           actionItems[j].cleaned_text
         );
         
         if (similarity > 0.85) {
           duplicates.push({
             item1: actionItems[i],
             item2: actionItems[j],
             similarity: similarity
           });
         }
       }
     }
     
     return duplicates;
   }
   
   function calculateSimilarity(text1, text2) {
     // Levenshtein distance or cosine similarity
     // Simplified example:
     const words1 = new Set(text1.toLowerCase().split(' '));
     const words2 = new Set(text2.toLowerCase().split(' '));
     const intersection = new Set([...words1].filter(x => words2.has(x)));
     const union = new Set([...words1, ...words2]);
     return intersection.size / union.size;
   }
   ```

2. **Deduplication**:
   - Keep the action item with more context
   - Or merge both contexts into single task
   ```javascript
   const mergedItem = {
     text: duplicates[0].item1.text,
     context: `${duplicates[0].item1.context}\n\n[Also mentioned at ${duplicates[0].item2.timestamp}]\n${duplicates[0].item2.context}`,
     confidence_boost: 0.10 // Mentioned multiple times = important
   };
   ```

---

## 7. Type E: System Failures

### Edge Case E1: Zoho API Failure (After Retries)

**Description**: Cannot deploy task to Zoho after 3 retry attempts

**Impact**: Task deployment fails

**Resolution Strategy**:

1. **Error Queue**:
   ```javascript
   function handleDeploymentFailure(task, error) {
     // Store task in error queue (database or file)
     errorQueue.add({
       task: task,
       error: error,
       timestamp: new Date(),
       retry_count: 3,
       status: 'pending_manual_deploy'
     });
     
     // Send alert
     sendAdminAlert({
       severity: 'high',
       message: `Task deployment failed for "${task.title}"`,
       error: error.message,
       action_required: 'Manual deployment needed',
       task_details: task
     });
     
     // Slack notification
     slackNotify({
       channel: '#automation-errors',
       message: `🚨 Task deployment failed after 3 retries
       
       Task: ${task.title}
       Department: ${task.department}
       Meeting: ${task.meeting.title}
       Error: ${error.message}
       
       [View Error Queue] [Retry Manual Deployment]`
     });
   }
   ```

2. **Manual Recovery**:
   - Admin dashboard shows error queue
   - One-click retry deployment
   - Or manual task creation with pre-filled data

3. **Periodic Retry**:
   ```javascript
   // Every 30 minutes, retry failed tasks
   cron.schedule('*/30 * * * *', async () => {
     const failedTasks = errorQueue.getPending();
     
     for (const item of failedTasks) {
       try {
         await deployToZoho(item.task);
         errorQueue.markResolved(item.id);
       } catch (error) {
         // Still failing, leave in queue
         item.retry_count++;
       }
     }
   });
   ```

---

### Edge Case E2: AI API Unavailable

**Description**: OpenAI/Claude API is down or rate limited

**Impact**: Cannot perform AI classification

**Resolution Strategy**:

1. **Immediate Fallback**:
   ```javascript
   async function classifyWithFallback(actionItem) {
     try {
       return await aiClassify(actionItem);
     } catch (error) {
       console.log('AI API failed, using rule-based only');
       
       const ruleResult = ruleBasedClassify(actionItem);
       
       return {
         ...ruleResult,
         method: 'rule-based-fallback',
         note: 'AI unavailable, using rules only',
         confidence: Math.min(ruleResult.confidence, 0.75) // Cap confidence
       };
     }
   }
   ```

2. **Degraded Mode Notification**:
   ```
   Slack → #automation-status
   "⚠️ AI classification temporarily unavailable.
   System operating in rule-based mode.
   Confidence scores may be lower. Review queue may increase."
   ```

3. **Queue for Re-classification** (optional):
   - Store items classified in degraded mode
   - When AI recovers, re-classify and compare
   - If different result and low confidence → notify

---

### Edge Case E3: Webhook Delivery Failure

**Description**: Fireflies webhook doesn't reach Make.com

**Impact**: Meeting action items never processed

**Resolution Strategy**:

1. **Detection**:
   - Fireflies webhooks have delivery logs
   - Make.com has webhook history
   - If webhook expected but not received within 5 minutes → alert

2. **Backup Polling** (last resort):
   ```javascript
   // Every 15 minutes, check for new meetings via Fireflies API
   cron.schedule('*/15 * * * *', async () => {
     const recentMeetings = await firefliesAPI.getRecentMeetings({
       since: Date.now() - (20 * 60 * 1000) // Last 20 minutes
     });
     
     for (const meeting of recentMeetings) {
       const processed = checkIfProcessed(meeting.id);
       
       if (!processed) {
         console.log(`Webhook missed for meeting ${meeting.id}, processing now`);
         await processActionItems(meeting);
       }
     }
   });
   ```

3. **Monitoring**:
   - Track webhook success rate
   - Alert if < 95% over 24 hours

---

## 8. Edge Case Priority Matrix

| Edge Case | Frequency | Impact | Priority | Automation Level |
|-----------|-----------|--------|----------|------------------|
| A1: No clear department | Medium (8%) | Medium | High | Automated with notification |
| A2: Conflicting signals | Medium (12%) | Medium | High | Automated with validation |
| A3: Admin tasks | Low (3%) | Low | Medium | Automated (configurable) |
| B1: Sequential multi-dept | Low (5%) | High | High | Automated decomposition |
| B2: Parallel multi-dept | Medium (7%) | High | High | Automated dual-task |
| B3: Unclear primary | Low (4%) | Medium | Medium | Automated with transparency |
| C1: Malformed items | Low (2%) | Low | Low | Skip with notification |
| C2: Missing deadline | High (30%) | Low | Medium | Automated inference |
| C3: Missing assignee | High (40%) | None | Low | Expected behavior |
| D1: Zero action items | Medium (15%) | None | Low | Log only |
| D2: Discussion vs action | Medium (10%) | Medium | High | Filter + review queue |
| D3: Duplicates | Low (3%) | Low | Medium | Automated deduplication |
| E1: Zoho API failure | Very Low (<1%) | High | Critical | Error queue + alerts |
| E2: AI API failure | Low (1%) | Medium | High | Automatic fallback |
| E3: Webhook failure | Very Low (<0.5%) | High | Critical | Backup polling |

---

## 9. Edge Case Handling Summary

### Guiding Principles

1. **No Lost Items**: Every action item has a path, even if it's to a review queue
2. **Transparency**: When uncertain, communicate uncertainty clearly
3. **Graceful Degradation**: System continues operating even when components fail
4. **Learn and Improve**: Every edge case teaches the system something new
5. **Human-in-Loop for Ambiguity**: Low confidence → human decision, but system suggests

### Success Metrics

- **< 10% review queue rate**: Most items auto-deploy confidently
- **< 1% lost items**: Error queues catch failures
- **< 2% misclassified items**: High accuracy even with edge cases
- **100% edge cases handled**: No undefined behavior

---

## Next Steps

- **Implementation**: [08-Implementation-Guides/Make-Implementation.md](../08-Implementation-Guides/Make-Implementation.md)
- **Testing**: [10-Testing-Validation/Test-Scenarios.md](../10-Testing-Validation/Test-Scenarios.md)
- **Monitoring**: [07-Scalability-Reliability/Reliability-Framework.md](../07-Scalability-Reliability/Reliability-Framework.md)
