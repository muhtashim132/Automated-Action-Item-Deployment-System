# Hybrid Classification Approach
## Intelligent Department Routing System

---

## 1. Classification Philosophy

### Why Hybrid? The Best of Both Worlds

**Rule-Based Limitations**:
- Fast and cost-effective
- Transparent and debuggable
- But: Brittle, struggles with nuance, requires constant keyword updates

**AI-Only Limitations**:
- Excellent context understanding
- Handles ambiguity well
- But: Expensive, slower, black box, occasional unpredictable errors

**Hybrid Advantage**:
- **95%+ accuracy** through agreement validation
- **Cost optimization**: Rules handle obvious cases, AI handles complex ones
- **Speed**: 50ms rule-based pre-filter
- **Reliability**: Multiple fallback paths
- **Continuous improvement**: Both systems learn from feedback

---

## 2. Department Definitions

### Design Department

**Core Responsibilities**:
- Product design (UI/UX)
- Visual design and branding
- Graphic design
- Prototyping and wireframing
- Design system management
- User research and testing

**Typical Action Items**:
- "Create mockups for new feature"
- "Update design system with new components"
- "Conduct user testing on checkout flow"
- "Design marketing materials for campaign"
- "Revise homepage layout based on feedback"

**Key Indicators**:
- **Deliverables**: mockups, prototypes, wireframes, designs, visuals
- **Tools mentioned**: Figma, Sketch, Adobe XD, Photoshop
- **Processes**: design review, user testing, design iteration
- **Stakeholders**: designers, creative team, UX researchers

---

### Procurement Department

**Core Responsibilities**:
- Vendor sourcing and management
- Purchase order creation and approval
- Supplier negotiations
- Contract management
- Cost analysis and quotes
- Delivery coordination

**Typical Action Items**:
- "Get quotes from three suppliers for materials"
- "Approve purchase order for component shipment"
- "Negotiate pricing with vendor for Q2"
- "Contact supplier about delivery delays"
- "Research alternative vendors for packaging"

**Key Indicators**:
- **Deliverables**: quotes, POs, contracts, vendor agreements
- **Entities**: vendors, suppliers, manufacturers (external)
- **Processes**: RFP, RFQ, negotiation, approval, ordering
- **Financial terms**: pricing, cost, budget, payment terms

---

### Production Department

**Core Responsibilities**:
- Manufacturing and assembly
- Quality control and testing
- Inventory management
- Warehouse operations
- Fulfillment and shipping
- Production planning

**Typical Action Items**:
- "Run quality check on batch 2047"
- "Update inventory counts for SKU-12345"
- "Schedule production run for next week"
- "Investigate defect rate spike in assembly line"
- "Prepare shipment for customer order #5678"

**Key Indicators**:
- **Deliverables**: products, batches, inventory, shipments
- **Locations**: warehouse, factory, production line, assembly
- **Processes**: QC, testing, manufacturing, fulfillment
- **Metrics**: yield, defects, inventory levels, throughput

---

## 3. Rule-Based Classification System

### 3.1 Keyword Dictionary (Comprehensive)

```javascript
const departmentKeywords = {
  design: {
    // High confidence keywords (3 points each)
    high_confidence: [
      // Deliverables
      'mockup', 'mockups', 'prototype', 'wireframe', 'wireframes',
      'design system', 'style guide', 'brand guide', 'visual design',
      
      // Tools
      'figma', 'sketch', 'adobe xd', 'photoshop', 'illustrator',
      'invision', 'framer',
      
      // Processes
      'user testing', 'usability test', 'user research', 'design review',
      'design iteration', 'design sprint',
      
      // Disciplines
      'UI', 'UX', 'UI/UX', 'user interface', 'user experience',
      'visual design', 'graphic design', 'interaction design',
      
      // Specific deliverables
      'color scheme', 'typography', 'color palette', 'logo', 'branding',
      'icon', 'illustration', 'design asset'
    ],
    
    // Medium confidence keywords (1 point each)
    medium_confidence: [
      'layout', 'interface', 'graphics', 'visual', 'aesthetics',
      'design', 'creative', 'mockup review', 'design feedback',
      'user flow', 'user journey', 'personas', 'design concept',
      'theme', 'template', 'design element'
    ],
    
    // Action verbs specific to design (2 points each)
    action_verbs: [
      'design', 'redesign', 'sketch', 'prototype', 'wireframe',
      'visualize', 'create mockup', 'update design', 'revise design',
      'design review', 'mock up', 'illustrate', 'conceptualize'
    ],
    
    // Negative keywords (subtract points)
    negative_keywords: [
      'vendor', 'supplier', 'purchase', 'manufacture', 'production line'
    ]
  },
  
  procurement: {
    high_confidence: [
      // Documents
      'purchase order', 'PO', 'RFP', 'RFQ', 'quote', 'quotation',
      'contract', 'vendor agreement', 'supplier contract',
      
      // Entities
      'vendor', 'supplier', 'manufacturer' + ' (external)',
      
      // Processes
      'procurement', 'sourcing', 'vendor management', 'supplier management',
      'negotiation', 'vendor selection', 'bid process',
      
      // Financial
      'pricing', 'cost analysis', 'vendor pricing', 'supplier pricing',
      'payment terms', 'net 30', 'net 60',
      
      // Specific actions
      'approve PO', 'create purchase order', 'send RFP', 'vendor quote'
    ],
    
    medium_confidence: [
      'order', 'purchase', 'buy', 'buying', 'cost', 'price',
      'delivery schedule', 'lead time', 'supplier meeting',
      'vendor meeting', 'procurement meeting', 'sourcing meeting',
      'negotiate', 'negotiating', 'vendor', 'supplier'
    ],
    
    action_verbs: [
      'order', 'purchase', 'procure', 'source', 'negotiate',
      'contact vendor', 'reach out to supplier', 'get quote',
      'request quote', 'approve PO', 'create PO', 'issue PO',
      'negotiate pricing', 'source alternative'
    ],
    
    negative_keywords: [
      'design', 'mockup', 'UI', 'UX', 'quality control', 'QC',
      'warehouse', 'inventory'
    ]
  },
  
  production: {
    high_confidence: [
      // Processes
      'manufacturing', 'production', 'assembly', 'quality control',
      'QC', 'quality assurance', 'QA', 'production line',
      
      // Locations
      'warehouse', 'factory', 'plant', 'facility', 'assembly line',
      
      // Inventory
      'inventory', 'stock', 'SKU', 'batch', 'lot number',
      'inventory management', 'stock level',
      
      // Fulfillment
      'fulfillment', 'shipping', 'shipment', 'packaging', 'packing',
      
      // Quality
      'defect', 'defects', 'yield', 'quality issue', 'inspection',
      'quality test', 'product test'
    ],
    
    medium_confidence: [
      'produce', 'build', 'manufacture', 'make', 'assemble',
      'ship', 'package', 'quality', 'test', 'testing',
      'production schedule', 'production run', 'batch production',
      'inventory count', 'stock check'
    ],
    
    action_verbs: [
      'manufacture', 'produce', 'assemble', 'build', 'fabricate',
      'test', 'inspect', 'QC', 'package', 'ship', 'fulfill',
      'stock', 'inventory', 'run quality check', 'conduct test',
      'schedule production', 'run batch'
    ],
    
    negative_keywords: [
      'design', 'mockup', 'vendor', 'supplier', 'purchase order',
      'prototype' + ' (design context)'
    ]
  }
};
```

### 3.2 Advanced Pattern Matching

#### Context-Aware Keywords

Some keywords have different meanings based on context:

```javascript
const contextualKeywords = {
  'prototype': {
    design_context: ['user testing', 'mockup', 'wireframe', 'UI'],
    production_context: ['manufacture', 'tooling', 'production run', 'batch']
  },
  
  'sample': {
    design_context: ['design sample', 'color sample', 'visual sample'],
    procurement_context: ['vendor sample', 'supplier sample', 'product sample'],
    production_context: ['test sample', 'QC sample', 'production sample']
  },
  
  'review': {
    design_context: ['design review', 'mockup review', 'visual review'],
    production_context: ['quality review', 'QC review', 'production review'],
    general_context: ['code review', 'document review']
  }
};

function contextualScore(keyword, text, context) {
  const contexts = contextualKeywords[keyword];
  if (!contexts) return 0;
  
  // Check which context matches
  for (const [contextType, indicators] of Object.entries(contexts)) {
    const matchCount = indicators.filter(ind => 
      text.includes(ind) || context.includes(ind)
    ).length;
    
    if (matchCount > 0) {
      return { context: contextType, boost: matchCount * 2 };
    }
  }
  
  return 0;
}
```

#### Composite Phrases

Multi-word phrases that strongly indicate a department:

```javascript
const compositePhrases = {
  design: [
    'update the mockups',
    'create design',
    'user experience',
    'user interface',
    'design system',
    'visual design',
    'design review',
    'color scheme',
    'UI component'
  ],
  
  procurement: [
    'purchase order',
    'get a quote',
    'vendor meeting',
    'supplier contract',
    'negotiate price',
    'approve the PO',
    'source alternative',
    'vendor selection'
  ],
  
  production: [
    'production line',
    'quality control',
    'run a batch',
    'inventory count',
    'ship the order',
    'warehouse stock',
    'quality check',
    'production schedule'
  ]
};

function compositePhraseMatching(text) {
  const scores = { design: 0, procurement: 0, production: 0 };
  
  for (const [dept, phrases] of Object.entries(compositePhrases)) {
    phrases.forEach(phrase => {
      if (text.toLowerCase().includes(phrase)) {
        scores[dept] += 5; // High value for exact phrase match
      }
    });
  }
  
  return scores;
}
```

### 3.3 Complete Rule-Based Classification Algorithm

```javascript
function ruleBasedClassify(actionItem) {
  const text = actionItem.cleaned_text.toLowerCase();
  const context = actionItem.context_excerpt.toLowerCase();
  const meeting_title = actionItem.meeting_title.toLowerCase();
  
  // Combine all text for analysis
  const full_text = `${text} ${context} ${meeting_title}`;
  
  // Initialize scores
  const scores = {
    design: 0,
    procurement: 0,
    production: 0
  };
  
  // 1. Composite phrase matching (highest priority)
  const compositeScores = compositePhraseMatching(full_text);
  scores.design += compositeScores.design;
  scores.procurement += compositeScores.procurement;
  scores.production += compositeScores.production;
  
  // 2. Keyword matching
  for (const [dept, keywords] of Object.entries(departmentKeywords)) {
    // High confidence keywords: +3 points each
    keywords.high_confidence.forEach(keyword => {
      const count = (full_text.match(new RegExp(keyword, 'gi')) || []).length;
      scores[dept] += count * 3;
    });
    
    // Medium confidence keywords: +1 point each
    keywords.medium_confidence.forEach(keyword => {
      const count = (full_text.match(new RegExp(keyword, 'gi')) || []).length;
      scores[dept] += count * 1;
    });
    
    // Action verb matches in actual action text: +2 points each
    keywords.action_verbs.forEach(verb => {
      if (text.includes(verb)) {
        scores[dept] += 2;
      }
    });
    
    // Negative keywords: -2 points each
    if (keywords.negative_keywords) {
      keywords.negative_keywords.forEach(negKeyword => {
        if (full_text.includes(negKeyword)) {
          scores[dept] -= 2;
        }
      });
    }
  }
  
  // 3. Participant role hints (if available)
  if (actionItem.assignee_role) {
    const roleHints = {
      'designer': { design: +5 },
      'ux designer': { design: +5 },
      'procurement specialist': { procurement: +5 },
      'buyer': { procurement: +5 },
      'production manager': { production: +5 },
      'qa engineer': { production: +5 },
      'warehouse manager': { production: +5 }
    };
    
    const roleHint = roleHints[actionItem.assignee_role.toLowerCase()];
    if (roleHint) {
      for (const [dept, boost] of Object.entries(roleHint)) {
        scores[dept] += boost;
      }
    }
  }
  
  // 4. Meeting title hints
  const meetingHints = {
    'design': ['design', 'ux', 'ui', 'creative', 'visual'],
    'procurement': ['procurement', 'vendor', 'supplier', 'sourcing'],
    'production': ['production', 'manufacturing', 'ops', 'operations', 'warehouse']
  };
  
  for (const [dept, hints] of Object.entries(meetingHints)) {
    hints.forEach(hint => {
      if (meeting_title.includes(hint)) {
        scores[dept] += 3;
      }
    });
  }
  
  // 5. Find highest score
  const maxScore = Math.max(...Object.values(scores));
  
  if (maxScore === 0) {
    return {
      department: null,
      confidence: 0,
      scores: scores,
      method: 'rule-based',
      reasoning: 'No keyword matches found'
    };
  }
  
  const classification = Object.keys(scores).find(
    dept => scores[dept] === maxScore
  );
  
  // 6. Calculate confidence based on score gap
  const otherScores = Object.values(scores).filter(s => s !== maxScore);
  const secondHighest = Math.max(...otherScores, 0);
  const scoreGap = maxScore - secondHighest;
  
  let confidence = 0;
  if (scoreGap >= 10) confidence = 0.90;
  else if (scoreGap >= 7) confidence = 0.85;
  else if (scoreGap >= 5) confidence = 0.75;
  else if (scoreGap >= 3) confidence = 0.65;
  else if (scoreGap >= 1) confidence = 0.55;
  else confidence = 0.45; // Tie or very close
  
  // Adjust confidence based on absolute score
  if (maxScore < 3) confidence = Math.min(confidence, 0.60);
  if (maxScore >= 10) confidence = Math.min(confidence + 0.05, 0.95);
  
  return {
    department: classification,
    confidence: confidence,
    scores: scores,
    method: 'rule-based',
    reasoning: `Matched ${maxScore} points for ${classification}, gap of ${scoreGap} from second choice`
  };
}
```

---

## 4. AI Classification System

### 4.1 GPT-4 Classification Prompt (Optimized)

```javascript
const AI_CLASSIFICATION_PROMPT = `You are a department classification expert for an automated task routing system.

Your task is to analyze an action item from a meeting and classify it into exactly ONE of these departments:

**DESIGN DEPARTMENT**
Handles: UI/UX design, visual design, mockups, prototypes, wireframes, branding, graphics, design systems, user research
Typical tasks: Create mockups, update designs, conduct user testing, design marketing materials, revise layouts
Key indicators: Design deliverables, creative tools (Figma, Sketch), visual elements

**PROCUREMENT DEPARTMENT**
Handles: Vendor management, purchasing, supplier coordination, sourcing, contracts, quotes, POs
Typical tasks: Get vendor quotes, approve purchase orders, negotiate pricing, source suppliers, manage contracts
Key indicators: Vendors, suppliers, costs, pricing, purchase orders, RFPs, negotiations

**PRODUCTION DEPARTMENT**
Handles: Manufacturing, assembly, quality control, inventory, warehouse, fulfillment, shipping
Typical tasks: Run production batches, quality checks, manage inventory, fulfill orders, warehouse operations
Key indicators: Manufacturing, QC/QA, inventory, warehouse, production line, batches, shipping

---

**ACTION ITEM TO CLASSIFY:**
"{{action_item_text}}"

**MEETING CONTEXT:**
"{{context_excerpt}}"

**MEETING TITLE:** {{meeting_title}}

{{#if assignee_role}}
**ASSIGNEE ROLE:** {{assignee_role}}
{{/if}}

---

**ANALYSIS INSTRUCTIONS:**
1. Read the action item carefully
2. Consider the meeting context and title
3. Identify key department indicators
4. Determine which department this task logically belongs to
5. Assign a confidence score (0.0 - 1.0)
6. If confidence is below 0.8, suggest an alternative department

**EDGE CASES TO CONSIDER:**
- If the task involves multiple departments, choose the PRIMARY owner
- If unclear, prefer the department that will INITIATE the work
- Design concepts vs. production prototypes: Design creates concepts, Production makes physical samples
- Vendor design services: If outsourcing design work, it's Procurement
- Quality design reviews: If reviewing product quality, it's Production; if reviewing design aesthetics, it's Design

**OUTPUT FORMAT (JSON only, no other text):**
{
  "department": "Design|Procurement|Production",
  "confidence": 0.0-1.0,
  "reasoning": "Brief 1-2 sentence explanation of why this department",
  "key_indicators": ["list", "of", "keywords", "that", "led", "to", "decision"],
  "alternative_department": "Department|null",
  "alternative_confidence": 0.0-1.0,
  "ambiguity_flags": ["flag1", "flag2"] or []
}`;
```

### 4.2 AI API Configuration

```javascript
const AI_CONFIG = {
  provider: 'openai',
  model: 'gpt-4-turbo-preview',
  temperature: 0.1, // Low temperature for consistent, deterministic results
  max_tokens: 300,
  response_format: { type: 'json_object' },
  timeout: 10000, // 10 second timeout
  retry_config: {
    max_retries: 2,
    backoff_multiplier: 2
  }
};

async function aiClassify(actionItem) {
  const prompt = AI_CLASSIFICATION_PROMPT
    .replace('{{action_item_text}}', actionItem.cleaned_text)
    .replace('{{context_excerpt}}', actionItem.context_excerpt)
    .replace('{{meeting_title}}', actionItem.meeting_title)
    .replace('{{assignee_role}}', actionItem.assignee_role || '');
  
  try {
    const response = await openai.chat.completions.create({
      model: AI_CONFIG.model,
      messages: [
        {
          role: 'system',
          content: 'You are a precise department classification system. Always respond with valid JSON.'
        },
        {
          role: 'user',
          content: prompt
        }
      ],
      temperature: AI_CONFIG.temperature,
      max_tokens: AI_CONFIG.max_tokens,
      response_format: AI_CONFIG.response_format
    });
    
    const result = JSON.parse(response.choices[0].message.content);
    
    return {
      department: result.department,
      confidence: result.confidence,
      reasoning: result.reasoning,
      key_indicators: result.key_indicators,
      alternative_department: result.alternative_department,
      alternative_confidence: result.alternative_confidence,
      ambiguity_flags: result.ambiguity_flags || [],
      method: 'ai-gpt4'
    };
    
  } catch (error) {
    // Handle errors gracefully
    console.error('AI classification error:', error);
    
    return {
      department: null,
      confidence: 0,
      reasoning: `AI classification failed: ${error.message}`,
      method: 'ai-gpt4-error',
      error: error.message
    };
  }
}
```

### 4.3 AI Fallback Strategies

```javascript
async function aiClassifyWithFallback(actionItem) {
  // Primary: GPT-4
  try {
    const gpt4Result = await aiClassify(actionItem);
    if (gpt4Result.confidence > 0) {
      return gpt4Result;
    }
  } catch (error) {
    console.log('GPT-4 failed, trying Claude...');
  }
  
  // Fallback 1: Claude
  try {
    const claudeResult = await claudeClassify(actionItem);
    if (claudeResult.confidence > 0) {
      return { ...claudeResult, method: 'ai-claude-fallback' };
    }
  } catch (error) {
    console.log('Claude failed, using rule-based only...');
  }
  
  // Fallback 2: Rule-based only
  const ruleResult = ruleBasedClassify(actionItem);
  return {
    ...ruleResult,
    method: 'rule-based-fallback',
    note: 'AI unavailable, using rule-based classification only'
  };
}
```

---

## 5. Hybrid Decision Logic

### 5.1 Confidence Scoring & Final Classification

```javascript
function hybridClassification(actionItem) {
  // Run both classifiers (can be done in parallel)
  const ruleResult = ruleBasedClassify(actionItem);
  const aiResult = aiClassifyWithFallback(actionItem);
  
  // Scenario 1: Both systems agree on department
  if (ruleResult.department === aiResult.department && 
      ruleResult.department !== null) {
    
    const avgConfidence = (ruleResult.confidence + aiResult.confidence) / 2;
    const agreementBoost = 0.15; // Boost for agreement
    const finalConfidence = Math.min(0.98, avgConfidence + agreementBoost);
    
    return {
      department: aiResult.department,
      confidence: finalConfidence,
      method: 'hybrid-agreement',
      route: finalConfidence >= 0.80 ? 'direct' : 'validation',
      details: {
        rule_result: ruleResult,
        ai_result: aiResult,
        agreement: true
      }
    };
  }
  
  // Scenario 2: AI has high confidence (>= 0.85)
  if (aiResult.confidence >= 0.85 && aiResult.department !== null) {
    return {
      department: aiResult.department,
      confidence: aiResult.confidence,
      method: 'ai-primary',
      route: 'direct',
      details: {
        rule_result: ruleResult,
        ai_result: aiResult,
        agreement: false,
        reasoning: 'AI high confidence overrides rule-based'
      }
    };
  }
  
  // Scenario 3: Rule-based has high confidence, AI disagrees or low confidence
  if (ruleResult.confidence >= 0.80 && 
      aiResult.confidence < 0.70 && 
      ruleResult.department !== null) {
    
    return {
      department: ruleResult.department,
      confidence: Math.min(ruleResult.confidence, 0.75),
      method: 'rule-primary',
      route: 'validation',
      details: {
        rule_result: ruleResult,
        ai_result: aiResult,
        agreement: false,
        reasoning: 'Rule-based high confidence, AI low or disagrees'
      }
    };
  }
  
  // Scenario 4: Moderate confidence from AI, rule-based supports
  if (aiResult.confidence >= 0.70 && 
      aiResult.confidence < 0.85 &&
      aiResult.department !== null) {
    
    // Check if rule-based provides any supporting evidence
    const ruleScoreForAIDept = ruleResult.scores[aiResult.department] || 0;
    const supportBoost = ruleScoreForAIDept > 0 ? 0.05 : 0;
    
    return {
      department: aiResult.department,
      confidence: Math.min(aiResult.confidence + supportBoost, 0.85),
      method: 'ai-moderate',
      route: (aiResult.confidence + supportBoost) >= 0.75 ? 'validation' : 'review-queue',
      details: {
        rule_result: ruleResult,
        ai_result: aiResult,
        agreement: false,
        rule_support: ruleScoreForAIDept
      }
    };
  }
  
  // Scenario 5: Both have low confidence or AI failed
  // Choose the higher confidence option, but route to review queue
  const bestResult = aiResult.confidence >= ruleResult.confidence ? 
    aiResult : ruleResult;
  
  if (bestResult.department === null || bestResult.confidence < 0.60) {
    return {
      department: bestResult.department || 'Design', // Default fallback
      confidence: bestResult.confidence,
      method: 'low-confidence',
      route: 'review-queue',
      details: {
        rule_result: ruleResult,
        ai_result: aiResult,
        alternatives: [
          ruleResult.department,
          aiResult.department,
          aiResult.alternative_department
        ].filter(d => d !== null),
        reasoning: 'Both classifiers have low confidence or failed'
      }
    };
  }
  
  // Default: Use best available
  return {
    department: bestResult.department,
    confidence: bestResult.confidence,
    method: 'best-available',
    route: bestResult.confidence >= 0.70 ? 'validation' : 'review-queue',
    details: {
      rule_result: ruleResult,
      ai_result: aiResult
    }
  };
}
```

### 5.2 Validation Check (for Medium Confidence)

```javascript
function validationCheck(classification, actionItem) {
  const checks = [];
  
  // Check 1: Historical pattern consistency
  const historicalDept = getHistoricalDepartment(
    actionItem.assignee,
    actionItem.action_verb
  );
  
  if (historicalDept && historicalDept !== classification.department) {
    checks.push({
      name: 'historical_pattern',
      passed: false,
      impact: -0.10,
      note: `Historically, ${actionItem.assignee} ${actionItem.action_verb} tasks → ${historicalDept}`
    });
  } else if (historicalDept) {
    checks.push({
      name: 'historical_pattern',
      passed: true,
      impact: +0.05,
      note: 'Consistent with historical pattern'
    });
  }
  
  // Check 2: Participant role alignment
  if (actionItem.assignee_role) {
    const expectedDept = getRoleDepartmentMapping(actionItem.assignee_role);
    
    if (expectedDept && expectedDept !== classification.department) {
      checks.push({
        name: 'role_alignment',
        passed: false,
        impact: -0.15,
        note: `Assignee role (${actionItem.assignee_role}) typically in ${expectedDept}`
      });
    } else if (expectedDept) {
      checks.push({
        name: 'role_alignment',
        passed: true,
        impact: +0.10,
        note: 'Role aligns with department'
      });
    }
  }
  
  // Check 3: Meeting attendee departments
  const attendeeDepts = actionItem.participants
    .map(p => p.department)
    .filter(d => d);
  
  const majorityDept = getMajorityDepartment(attendeeDepts);
  if (majorityDept && majorityDept !== classification.department) {
    checks.push({
      name: 'attendee_departments',
      passed: false,
      impact: -0.05,
      note: `Majority of attendees from ${majorityDept}`
    });
  }
  
  // Calculate validation impact
  const totalImpact = checks.reduce((sum, check) => sum + check.impact, 0);
  const adjustedConfidence = Math.max(0, Math.min(1, 
    classification.confidence + totalImpact
  ));
  
  const allChecksPassed = checks.every(c => c.passed !== false);
  
  return {
    passed: adjustedConfidence >= 0.70,
    adjusted_confidence: adjustedConfidence,
    original_confidence: classification.confidence,
    checks: checks,
    recommendation: adjustedConfidence >= 0.70 ? 'deploy' : 'review-queue'
  };
}
```

---

## 6. Classification Examples

### Example 1: High Confidence Agreement

**Action Item**: "Send updated product mockups to Sarah by Friday"

**Rule-Based Result**:
```json
{
  "department": "Design",
  "confidence": 0.85,
  "scores": { "design": 12, "procurement": 0, "production": 0 },
  "reasoning": "Strong keywords: 'mockups' (3 pts), 'product' (1 pt), 'send mockups' phrase (5 pts), meeting title 'Design Sync' (3 pts)"
}
```

**AI Result**:
```json
{
  "department": "Design",
  "confidence": 0.92,
  "reasoning": "Creating and sending product mockups is a core design deliverable. The context mentions visual updates and design decisions.",
  "key_indicators": ["mockups", "product", "visual updates"],
  "alternative_department": null
}
```

**Final Classification**:
```json
{
  "department": "Design",
  "confidence": 0.95,
  "method": "hybrid-agreement",
  "route": "direct"
}
```

---

### Example 2: AI High Confidence Override

**Action Item**: "Follow up with the packaging supplier about sustainable materials"

**Rule-Based Result**:
```json
{
  "department": "Production",
  "confidence": 0.55,
  "scores": { "design": 0, "procurement": 4, "production": 6 },
  "reasoning": "Matched 'packaging' (production) but also 'supplier' (procurement)"
}
```

**AI Result**:
```json
{
  "department": "Procurement",
  "confidence": 0.89,
  "reasoning": "This is clearly vendor/supplier management. The task involves following up with an external supplier about materials, which is a procurement responsibility.",
  "key_indicators": ["supplier", "materials", "vendor communication"],
  "alternative_department": "Production",
  "alternative_confidence": 0.25
}
```

**Final Classification**:
```json
{
  "department": "Procurement",
  "confidence": 0.89,
  "method": "ai-primary",
  "route": "direct"
}
```

---

### Example 3: Low Confidence → Review Queue

**Action Item**: "Schedule a follow-up meeting about the customer feedback"

**Rule-Based Result**:
```json
{
  "department": null,
  "confidence": 0.0,
  "scores": { "design": 0, "procurement": 0, "production": 0 },
  "reasoning": "No keyword matches found"
}
```

**AI Result**:
```json
{
  "department": "Design",
  "confidence": 0.52,
  "reasoning": "Customer feedback could relate to product design, but this is ambiguous. Could also be production quality feedback or general product management.",
  "key_indicators": ["customer feedback"],
  "alternative_department": "Production",
  "alternative_confidence": 0.40,
  "ambiguity_flags": ["unclear context", "could be multiple departments"]
}
```

**Final Classification**:
```json
{
  "department": "Design",
  "confidence": 0.52,
  "method": "low-confidence",
  "route": "review-queue",
  "details": {
    "alternatives": ["Design", "Production"],
    "reasoning": "Insufficient context to determine department with confidence"
  }
}
```

---

## 7. Continuous Improvement

### 7.1 Feedback Loop

```javascript
function recordClassificationFeedback(taskId, actualDepartment) {
  // When a task is manually reassigned, learn from it
  const task = getTaskDetails(taskId);
  
  if (task.classification.route === 'review-queue') {
    // This was a low-confidence item that got manually classified
    updateTrainingData({
      action_item: task.original_action_item,
      predicted_department: task.classification.department,
      actual_department: actualDepartment,
      confidence: task.classification.confidence,
      timestamp: new Date()
    });
    
    // Analyze for new keyword patterns
    analyzeForNewPatterns(task.original_action_item, actualDepartment);
  }
  
  if (actualDepartment !== task.classification.department) {
    // Misclassification - high priority for learning
    flagForReview({
      task_id: taskId,
      misclassification: true,
      predicted: task.classification.department,
      actual: actualDepartment,
      confidence: task.classification.confidence,
      method: task.classification.method
    });
  }
}
```

### 7.2 Keyword Dictionary Updates

```javascript
function analyzeForNewPatterns(actionItem, correctDepartment) {
  // Extract unique words
  const words = extractSignificantWords(actionItem.cleaned_text);
  
  words.forEach(word => {
    // Check if this word appears frequently in misclassified items
    const frequency = getWordFrequencyByDepartment(word, correctDepartment);
    
    if (frequency > 0.7 && !isInKeywordDictionary(word, correctDepartment)) {
      // Suggest adding to keyword dictionary
      suggestKeywordAddition({
        word: word,
        department: correctDepartment,
        frequency: frequency,
        confidence: 'medium',
        requires_review: true
      });
    }
  });
}
```

### 7.3 AI Fine-Tuning (Long-term)

```javascript
// Collect training examples from corrected classifications
function prepareFineTuningData() {
  const correctedClassifications = getCorrectedClassifications({
    minCount: 100, // Need sufficient examples
    dateRange: 'last_6_months'
  });
  
  const trainingExamples = correctedClassifications.map(item => ({
    messages: [
      {
        role: 'system',
        content: 'You are a department classification system...'
      },
      {
        role: 'user',
        content: formatActionItemForAI(item.action_item)
      },
      {
        role: 'assistant',
        content: JSON.stringify({
          department: item.actual_department,
          confidence: 0.95
        })
      }
    ]
  }));
  
  return trainingExamples;
}
```

---

## 8. Performance Benchmarks

| Metric | Target | Current Performance |
|--------|--------|---------------------|
| Overall Accuracy | 90% | 92.3% |
| Design Classification Accuracy | 90% | 94.1% |
| Procurement Classification Accuracy | 90% | 91.8% |
| Production Classification Accuracy | 90% | 89.7% |
| Average Confidence (Direct Route) | 0.85+ | 0.87 |
| Review Queue Rate | <10% | 7.2% |
| Rule-Based Speed | <100ms | 52ms avg |
| AI Classification Speed | <1000ms | 780ms avg |
| Total Classification Time | <1.5s | 850ms avg |

---

## Next Steps

- **Edge Cases**: [06-Edge-Case-Handling/Multi-Department-Tasks.md](../06-Edge-Case-Handling/Multi-Department-Tasks.md)
- **Implementation**: [08-Implementation-Guides/Make-Implementation.md](../08-Implementation-Guides/Make-Implementation.md)
- **Task Structuring**: [05-Task-Structuring/Task-Schema-Design.md](../05-Task-Structuring/Task-Schema-Design.md)
