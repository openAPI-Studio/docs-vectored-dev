//go:build wasip1

// ticket-step: an automation action for wiki spaces.
package main

import (
	"encoding/json"
	"fmt"

	"vectored.dev/plugin-sdk/go/guest"
)

func init() {
	guest.Action("open_ticket", func(c guest.StepCall) guest.StepResult {
		project, _ := c.Input["project"].(string)
		title, _ := c.Input["title"].(string)
		details, _ := c.Input["details"].(string)
		body, _ := json.Marshal(map[string]string{
			"project": project,
			"title":   title,
			"details": details,
			// CallID is the same on every retry of this step in this run:
			// the tracker files one ticket however often we're called.
			"idempotencyKey": c.CallID,
		})
		// The host adds the Authorization header from the tracker_token
		// secret; the plugin never sees the token.
		resp, err := guest.Fetch(guest.Request{
			Method:  "POST",
			URL:     "https://tracker.example.com/api/issues",
			Headers: map[string]string{"Content-Type": "application/json"},
			Body:    body,
		})
		if err != nil {
			return guest.StepError("tracker unreachable: "+err.Error(), false) // retried with the run
		}
		switch {
		case resp.Status == 401 || resp.Status == 403:
			return guest.StepError("the tracker refused the token", true) // retrying won't help
		case resp.Status >= 300:
			return guest.StepError(fmt.Sprintf("tracker answered %d", resp.Status), resp.Status < 500)
		}
		var issue struct {
			Key string `json:"key"`
			URL string `json:"url"`
		}
		if err := json.Unmarshal(resp.Body, &issue); err != nil {
			return guest.StepError("unexpected answer from the tracker", true)
		}
		return guest.Done(map[string]any{"ticket_key": issue.Key, "ticket_url": issue.URL})
	})
}

func main() {}
