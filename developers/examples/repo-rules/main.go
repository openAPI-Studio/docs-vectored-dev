//go:build wasip1

// repo-rules: a Depotex plugin that checks repositories as they are created.
package main

import (
	"strings"

	"vectored.dev/plugin-sdk/go/guest"
)

func init() {
	guest.Handle(func(e guest.Event) guest.Result {
		if e.Event != "depot.repository.create" {
			return guest.Allow()
		}
		if e.Phase == "before" {
			return before(e)
		}
		return after(e)
	})
}

// before runs inside the request: it may refuse the repository or change
// its mutable fields (here: description).
func before(e guest.Event) guest.Result {
	name, _ := e.Payload["name"].(string)
	for _, p := range strings.Split(e.Settings.String("blocked_prefixes", ""), ",") {
		if p = strings.TrimSpace(p); p != "" && strings.HasPrefix(name, p) {
			return guest.Deny("Repository names can't start with \"" + p + "\".")
		}
	}
	if d, _ := e.Payload["description"].(string); d == "" {
		e.Payload["description"] = "Created by " + e.Actor
		return guest.Modify(e.Payload)
	}
	return guest.Allow()
}

// after runs once the repository exists, outside the request, and may be
// delivered more than once: DeliveryID is the same on every retry.
func after(e guest.Event) guest.Result {
	name, _ := e.Payload["name"].(string)
	kind, _ := e.Payload["type"].(string)
	if kind == "proxy" && e.Settings.Bool("alert_on_proxy", true) {
		guest.CreateAlert(guest.Alert{
			Severity:   "info",
			TargetType: "role",
			TargetValue: []string{"super_admin"},
			Title:      "New proxy repository " + name,
			Message:    "Created by " + e.Actor + ".",
			Category:   "repo-rules",
		})
	}
	guest.Log("info", "repository created: "+name)
	return guest.Allow()
}

func main() {}
