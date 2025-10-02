# Model Comparison Report
**Date:** 2025-10-01
**Task:** Legal Email Thread Processing - Helix Acquisition Confidentiality Agreement

---

## Performance Summary

| Model | Provider | Latency | Cost | Valid JSON | Field Count Accuracy |
|-------|----------|---------|------|------------|---------------------|
| **Gemini Flash** | Google | 16.77s | **$0.000612** | ✓ | **100%** |
| **GPT-4o-mini** | OpenAI | **13.06s** | $0.000825 | ✓ | 25% |
| **Claude Haiku** | Anthropic | 13.70s | $0.007962 | ✓ | 50% |

**Winner:** Gemini Flash (best quality + cheapest price)

---

## Expected Output (Gold Standard)

```json
{
  "summary": "John Smith has been working with Sarah Langford and Emily Chen at Acme LLC on finalizing a Confidentiality Agreement for the Helix acquisition. John reviewed the agreement, coordinated with Helix's GC David Patel, and got the agreement signed. However, in a recent email, John noted that something else came up and they need to reopen the topic, so they plan to meet next week to discuss further.",
  "noActionReason": null,
  "tasks": [
    {
      "TaskDoerEmail": "johnsmith@clevermore.onmicrosoft.com",
      "TaskMakerEmail": "sarah.langford@acmellc.com",
      "title": "Review and sign Confidentiality Agreement for Helix acquisition",
      "summary": "You reviewed the Confidentiality Agreement, coordinated with Helix's GC David Patel, and got the agreement signed. However, in a recent email you noted that something else came up and they need to reopen the topic, so you plan to meet with Sarah next week to discuss further.",
      "importance": "high",
      "urgency": "medium",
      "dueDate": null,
      "duration": 60,
      "clientMatter": "Helix Acquisition",
      "generalTopic": "contract review",
      "specificTopic": "confidentiality agreement review",
      "sourceEmailNumber": 1,
      "linkedCalendarIndex": null,
      "status": "in_progress",
      "statusEmailNumber": 7,
      "existingTaskIndex": null
    },
    {
      "TaskDoerEmail": "johnsmith@clevermore.onmicrosoft.com",
      "TaskMakerEmail": "sarah.langford@acmellc.com",
      "title": "Let Sarah know about access to Helix background materials",
      "summary": "Sarah Langford asked if you had gotten access to Helix's backgrond materials yet, but you did not acknowledge her question. You should follow up with her about this requirement.",
      "importance": "medium",
      "urgency": "low",
      "dueDate": null,
      "duration": 15,
      "clientMatter": "Helix Acquisition",
      "generalTopic": "materials",
      "specificTopic": "background materials access",
      "sourceEmailNumber": 1,
      "linkedCalendarIndex": null,
      "status": "not_replied",
      "statusEmailNumber": 1,
      "existingTaskIndex": null
    }
  ],
  "calendar": [
    {
      "type": "meeting",
      "title": "Discuss Helix Acquisition Confidentiality Agreement",
      "parsedDateTime": {
        "start": "next thursday at Noon",
        "end": "next thursday at 1pm"
      },
      "location": null,
      "attendees": [
        "johnsmith@clevermore.onmicrosoft.com",
        "sarah.langford@acmellc.com"
      ],
      "details": "John noted that it was necessary to reopen discussions on the Confidentiality Agreement for Helix acquisition",
      "importance": "high",
      "sourceEmailNumber": 7,
      "linkedTaskIndices": [0]
    }
  ],
  "contacts": [
    {
      "name": "Sarah Langford",
      "email": "sarah.langford@acmellc.com",
      "company": "Acme LLC",
      "professionalNotes": "Counsel, M&A",
      "personalNotes": "Loves Italian food",
      "sourceEmailNumber": 1
    },
    {
      "name": "Emily Chen",
      "email": "emily.chen@acmellc.com",
      "company": "Acme LLC",
      "professionalNotes": "Associate, M&A",
      "personalNotes": "Taking maternity leave until December",
      "sourceEmailNumber": 3
    },
    {
      "name": "David Patel",
      "email": "david.patel@helix.com",
      "company": "Helix",
      "professionalNotes": "General Counsel",
      "personalNotes": null,
      "sourceEmailNumber": 5
    }
  ],
  "wikiEntities": [
    {
      "title": "Acme LLC",
      "content": "Acme LLC is the buyer in the Helix acquisition. SmithSmith LLC serves as legal counsel to Acme. John Smith at SmithSmith is coordinating with Acme's in-house counsel, Emily Chen and Sarah Langford, to execute this deal.",
      "category": "Companies",
      "sourceEmailNumber": 1
    },
    {
      "title": "Helix",
      "content": "Helix is the acquisition target being acquired by Acme LLC. SmithSmith LLC represents Acme in this transaction. David Patel, General Counsel at Helix, is the main point of contact.",
      "category": "Companies",
      "sourceEmailNumber": 1
    },
    {
      "title": "Helix Acquisition",
      "content": "Acme LLC is in the process of acquiring Helix. John Smith at SmithSmith is leading the legal work on this acquisition, including reviewing and finalizing a Confidentiality Agreement with Helix.",
      "category": "Projects",
      "sourceEmailNumber": 1
    }
  ]
}
```

---

## Claude Haiku Output

**Metrics:**
- Latency: 13.70s
- Cost: $0.007962
- Input tokens: 3,752
- Output tokens: 842
- Field count accuracy: 50% (2/4 sections correct)

**Key Differences:**
- ❌ **Missing Task**: Only 1 task vs expected 2 (missed the background materials follow-up)
- ❌ **Task Status**: Created meeting task with status "not_replied" instead of tracking the CA review as "in_progress"
- ✅ **Calendar**: Correctly created meeting entry
- ✅ **Contacts**: All 3 contacts present
- ❌ **Wiki Entities**: Only 1 project entry (missing Acme LLC and Helix company entries)
- ⚠️ **Task Assignment**: Task 1 has TaskMakerEmail = John (self-assigned meeting) vs expected Sarah as requester

```json
{
    "summary": "Helix Acquisition confidentiality agreement reviewed, signed, and returned. John initially confirmed agreement, but now wants to reopen discussion with Sarah next Thursday at lunchtime. Diligence materials pending.",
    "tasks": [
        {
            "TaskDoerEmail": "johnsmith@clevermore.onmicrosoft.com",
            "TaskMakerEmail": "johnsmith@clevermore.onmicrosoft.com",
            "title": "Meet with Sarah Langford about Helix Acquisition",
            "summary": "Discuss reopening confidentiality agreement and diligence process topics. Sarah from Acme LLC will attend to address your concerns.",
            "importance": "high",
            "urgency": "medium",
            "dueDate": "2025-10-09T12:00:00",
            "duration": 60,
            "clientMatter": "Helix Acquisition",
            "generalTopic": "meeting scheduling",
            "specificTopic": "acquisition agreement review",
            "sourceEmailNumber": 7,
            "status": "not_replied",
            "statusEmailNumber": null,
            "existingTaskIndex": null
        }
    ],
    "calendar": [
        {
            "type": "meeting",
            "title": "Helix Acquisition Discussion with Sarah Langford",
            "parsedDateTime": {
                "start": "next Thursday at lunchtime",
                "end": "next Thursday at 1pm"
            },
            "location": null,
            "attendees": [
                "johnsmith@clevermore.onmicrosoft.com",
                "sarah.langford@acmellc.com"
            ],
            "details": "Review confidentiality agreement and diligence process for Helix Acquisition",
            "importance": "high",
            "sourceEmailNumber": 7,
            "linkedTaskIndices": [0]
        }
    ],
    "contacts": [
        {
            "name": "Sarah Langford",
            "email": "sarah.langford@acmellc.com",
            "company": "Acme LLC",
            "professionalNotes": "Counsel, involved in Helix Acquisition legal process",
            "personalNotes": null,
            "sourceEmailNumber": 1
        },
        {
            "name": "David Patel",
            "email": "david.patel@helix.com",
            "company": "Helix",
            "professionalNotes": "General Counsel, involved in Helix Acquisition",
            "personalNotes": null,
            "sourceEmailNumber": 5
        },
        {
            "name": "Emily Chen",
            "email": "emily.chen@acmellc.com",
            "company": "Acme LLC",
            "professionalNotes": "Team member going on maternity leave, involved in Helix Acquisition",
            "personalNotes": "On maternity leave from next week until December",
            "sourceEmailNumber": 3
        }
    ],
    "wikiEntities": [
        {
            "title": "Helix Acquisition",
            "content": "Ongoing merger or acquisition transaction involving Acme LLC and Helix. Key legal process includes confidentiality agreement and due diligence. Project involves legal counsel Sarah Langford, David Patel, and John Smith.",
            "category": "Projects",
            "sourceEmailNumber": 1
        }
    ]
}
```

---

## GPT-4o-mini Output

**Metrics:**
- Latency: 13.06s (fastest!)
- Cost: $0.000825
- Input tokens: 3,315
- Output tokens: 547
- Field count accuracy: 25% (1/4 sections correct)

**Key Differences:**
- ❌ **Missing Task**: Only 1 task vs expected 2 (missed the background materials follow-up)
- ❌ **Calendar**: Empty array (missed meeting creation)
- ✅ **Contacts**: All 3 contacts present
- ❌ **Wiki Entities**: Empty array (missed all 3 company/project entries)
- ⚠️ **Task Focus**: Created "reopen discussion" task instead of tracking original CA review task

```json
{
  "summary": "John received a Confidentiality Agreement from Sarah Langford regarding the Helix acquisition and has reviewed it, finding it satisfactory. He signed the agreement and sent it to David Patel for processing. John indicated a need to reopen discussions on this topic in an email sent to Sarah Langford, suggesting a meeting next Thursday to discuss further. Emily Chen is on maternity leave and directed others to Sarah for ongoing concerns.",
  "noActionReason": null,
  "tasks": [
    {
      "TaskDoerEmail": "johnsmith@clevermore.onmicrosoft.com",
      "TaskMakerEmail": "sarah.langford@acmellc.com",
      "title": "Reopen discussion on Helix Acquisition",
      "summary": "You have indicated that you are not done with the Helix Confidentiality Agreement discussions and need to revisit this topic. You proposed a meeting for next Thursday around lunchtime.",
      "importance": "medium",
      "urgency": "medium",
      "dueDate": "2025-10-08T12:00:00",
      "duration": 60,
      "clientMatter": "Helix Acquisition",
      "generalTopic": "meeting scheduling",
      "specificTopic": "discussion on Confidentiality Agreement",
      "sourceEmailNumber": 7,
      "linkedCalendarIndex": null,
      "status": "not_replied",
      "statusEmailNumber": null,
      "existingTaskIndex": null
    }
  ],
  "calendar": [],
  "contacts": [
    {
      "name": "Sarah Langford",
      "email": "sarah.langford@acmellc.com",
      "company": "Acme LLC",
      "professionalNotes": "Counsel involved in the Helix Acquisition.",
      "personalNotes": "Enjoys dining at Italian restaurants.",
      "sourceEmailNumber": 1
    },
    {
      "name": "David Patel",
      "email": "david.patel@helix.com",
      "company": "Helix",
      "professionalNotes": "General Counsel at Helix, involved in the Helix Acquisition.",
      "personalNotes": null,
      "sourceEmailNumber": 5
    },
    {
      "name": "Emily Chen",
      "email": "emily.chen@acmellc.com",
      "company": "Acme LLC",
      "professionalNotes": "Counsel on maternity leave, involved in the Helix Acquisition.",
      "personalNotes": "On maternity leave until December.",
      "sourceEmailNumber": 3
    }
  ],
  "wikiEntities": []
}
```

---

## Gemini Flash Output ⭐ BEST QUALITY

**Metrics:**
- Latency: 16.77s
- Cost: $0.000612 (cheapest!)
- Input tokens: 3,440
- Output tokens: 1,180
- Field count accuracy: 100% (4/4 sections correct)

**Key Differences:**
- ✅ **Tasks**: Correctly identified 2 tasks
- ✅ **Calendar**: Correctly created meeting entry
- ✅ **Contacts**: All 3 contacts present
- ✅ **Wiki Entities**: All 3 entries present
- ⚠️ **Task 1 Details**: Different framing - focused on "determine materials access" vs "review CA" but captures same underlying action
- ⚠️ **Task Importance**: Task 2 marked "critical" vs expected "high"
- ⚠️ **Wiki Content**: Different company relationship descriptions (less detail about SmithSmith's role)

```json
{
  "summary": "The thread initially focused on reviewing and finalizing the Confidentiality Agreement (CA) for the Helix Acquisition. John confirmed review (E2, E4), signed it, and David Patel (Helix GC) confirmed receipt (E5). However, two weeks later (E7), John abruptly stated the topic needs to be reopened due to a new issue and proposed a meeting with Sarah Langford for next Thursday around lunchtime. One outstanding action is confirming the status of Helix's background materials access.",
  "noActionReason": null,
  "tasks": [
    {
      "TaskDoerEmail": "johnsmith@clevermore.onmicrosoft.com",
      "TaskMakerEmail": "sarah.langford@acmellc.com",
      "title": "Determine if Helix provided access to background materials",
      "summary": "Sarah Langford asked you in Email 1/7 if Helix has provided access to their background diligence materials yet. You need to follow up on this status to keep the acquisition process moving.",
      "importance": "high",
      "urgency": "medium",
      "dueDate": null,
      "duration": 30,
      "clientMatter": "Helix Acquisition",
      "generalTopic": "diligence preparation",
      "specificTopic": "confirm access status",
      "sourceEmailNumber": 1,
      "linkedCalendarIndex": null,
      "status": "not_replied",
      "statusEmailNumber": null,
      "existingTaskIndex": null
    },
    {
      "TaskDoerEmail": "johnsmith@clevermore.onmicrosoft.com",
      "TaskMakerEmail": "johnsmith@clevermore.onmicrosoft.com",
      "title": "Meet with Sarah Langford to discuss reopening the Confidentiality Agreement topic",
      "summary": "You requested a meeting with Sarah Langford for next Thursday around lunchtime to discuss reopening the Confidentiality Agreement due to an unmentioned new development. This discussion is critical for restarting the CA finalization process.",
      "importance": "critical",
      "urgency": "high",
      "dueDate": "2025-10-09T12:00:00",
      "duration": 60,
      "clientMatter": "Helix Acquisition",
      "generalTopic": "contract negotiation",
      "specificTopic": "CA status review",
      "sourceEmailNumber": 7,
      "linkedCalendarIndex": 0,
      "status": "not_replied",
      "statusEmailNumber": null,
      "existingTaskIndex": null
    }
  ],
  "calendar": [
    {
      "type": "meeting",
      "title": "Discuss reopening Helix Confidentiality Agreement",
      "parsedDateTime": {
        "start": "next thursday around lunchtime",
        "end": "next thursday around 1:00 PM"
      },
      "location": null,
      "attendees": [
        "johnsmith@clevermore.onmicrosoft.com",
        "sarah.langford@acmellc.com"
      ],
      "details": "Discuss the need to reopen the Confidentiality Agreement topic for the Helix acquisition due to new developments, as requested by John in Email 7/7.",
      "importance": "high",
      "sourceEmailNumber": 7,
      "linkedTaskIndices": [
        1
      ]
    }
  ],
  "contacts": [
    {
      "name": "Sarah Langford",
      "email": "sarah.langford@acmellc.com",
      "company": "Acme LLC",
      "professionalNotes": "Counsel at Acme LLC. Key contact for the Helix Acquisition Confidentiality Agreement.",
      "personalNotes": null,
      "sourceEmailNumber": 1
    },
    {
      "name": "David Patel",
      "email": "david.patel@helix.com",
      "company": "Helix",
      "professionalNotes": "General Counsel (GC) for Helix. Responsible for the CA and preparing diligence materials.",
      "personalNotes": null,
      "sourceEmailNumber": 1
    },
    {
      "name": "Emily Chen",
      "email": "emily.chen@acmellc.com",
      "company": "Acme LLC",
      "professionalNotes": "Counsel at Acme LLC. Assisted with initial CA review, specifically Section 3 updates. Going on maternity leave until December.",
      "personalNotes": "Starting maternity leave next week until December.",
      "sourceEmailNumber": 1
    }
  ],
  "wikiEntities": [
    {
      "title": "Acme LLC",
      "content": "Acme LLC is legal counsel involved in the Helix Acquisition process. Sarah Langford and Emily Chen work here, focusing on transaction documentation like the Confidentiality Agreement.",
      "category": "Companies",
      "sourceEmailNumber": 1
    },
    {
      "title": "Helix",
      "content": "Helix is the target company in an ongoing acquisition. David Patel serves as General Counsel.",
      "category": "Companies",
      "sourceEmailNumber": 1
    },
    {
      "title": "Helix Acquisition",
      "content": "Active M&A project focused on acquiring Helix. The current stage involves finalizing the Confidentiality Agreement and preparing for diligence.",
      "category": "Projects",
      "sourceEmailNumber": 1
    }
  ]
}
```

---

## Key Insights

### Completeness
- **Gemini Flash**: Only model to get all 4 sections correct (tasks=2, calendar=1, contacts=3, wiki=3)
- **Claude Haiku**: Missing 1 task and 2 wiki entities
- **GPT-4o-mini**: Missing 1 task, calendar entry, and all wiki entities

### Task Understanding
- **Gold Standard**: Tracks the CA review as an ongoing "in_progress" task + separate background materials task
- **Gemini**: Reframed tasks around current state (materials follow-up + meeting prep)
- **Claude/GPT**: Only captured the meeting/reopening discussion

### Cost Efficiency
- **Gemini Flash** is **13x cheaper** than Claude Haiku ($0.000612 vs $0.007962)
- **Gemini Flash** is **1.3x cheaper** than GPT-4o-mini

### Recommendation
**Use Gemini Flash** - Best balance of quality (100% field accuracy), cost (cheapest), and reasonable latency.
