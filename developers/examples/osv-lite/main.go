//go:build wasip1

// osv-lite: answers Depotex's sbom.scan service with OSV.dev.
package main

import (
	"encoding/json"
	"fmt"
	"time"

	"vectored.dev/plugin-sdk/go/guest"
)

// pkg is one component Depotex asks about (sbom.scan input).
type pkg struct {
	PURL      string `json:"purl"`
	Ecosystem string `json:"ecosystem"`
	Name      string `json:"name"`
	Version   string `json:"version"`
}

// finding is one vulnerability in the answer.
type finding struct {
	PURL     string   `json:"purl"`
	ID       string   `json:"id"`
	Aliases  []string `json:"aliases,omitempty"`
	Summary  string   `json:"summary,omitempty"`
	Severity string   `json:"severity,omitempty"` // critical, high, medium, low, unknown
	Fixed    string   `json:"fixed,omitempty"`
}

func init() {
	guest.Serve("sbom.scan", func(c guest.ServiceCall) guest.ServiceResult {
		var in struct {
			Packages []pkg `json:"packages"`
		}
		if err := json.Unmarshal(c.Input, &in); err != nil {
			return guest.ServiceError("unexpected input")
		}
		ttl := time.Duration(c.Settings.Int("cache_hours", 6)) * time.Hour

		out := []finding{}
		var ask []pkg
		cached := 0
		for _, p := range in.Packages {
			if b, ok, err := guest.KVGet("purl:" + p.PURL); err == nil && ok {
				var fs []finding
				if json.Unmarshal(b, &fs) == nil {
					out = append(out, fs...)
					cached++
					continue
				}
			}
			ask = append(ask, p)
		}
		if len(ask) > 0 {
			fresh, err := query(ask)
			if err != nil {
				// An error is retried with the next vulnerability sync.
				return guest.ServiceError("OSV.dev: " + err.Error())
			}
			for _, p := range ask {
				fs := fresh[p.PURL]
				b, _ := json.Marshal(fs)
				_ = guest.KVSet("purl:"+p.PURL, b, ttl) // a full store only means no cache
				out = append(out, fs...)
			}
		}
		_, _ = guest.DBExec("INSERT INTO scan_runs (packages, findings, cached) VALUES ($1, $2, $3)",
			len(in.Packages), len(out), cached)
		return guest.Answer(map[string]any{"findings": out})
	})
}

// query asks OSV.dev about packages, one batch request.
func query(ps []pkg) (map[string][]finding, error) {
	type q struct {
		Package struct {
			PURL string `json:"purl"`
		} `json:"package"`
	}
	body := struct {
		Queries []q `json:"queries"`
	}{}
	for _, p := range ps {
		var one q
		one.Package.PURL = p.PURL
		body.Queries = append(body.Queries, one)
	}
	b, _ := json.Marshal(body)
	resp, err := guest.Fetch(guest.Request{
		Method:  "POST",
		URL:     "https://api.osv.dev/v1/querybatch",
		Headers: map[string]string{"Content-Type": "application/json"},
		Body:    b,
	})
	if err != nil {
		return nil, err
	}
	if resp.Status != 200 {
		return nil, fmt.Errorf("status %d", resp.Status)
	}
	var res struct {
		Results []struct {
			Vulns []struct {
				ID string `json:"id"`
			} `json:"vulns"`
		} `json:"results"`
	}
	if err := json.Unmarshal(resp.Body, &res); err != nil {
		return nil, err
	}
	out := map[string][]finding{}
	for i, r := range res.Results {
		if i >= len(ps) {
			break
		}
		for _, v := range r.Vulns {
			// The batch answer names vulnerabilities only. A fuller scanner
			// reads each one (GET /v1/vulns/{id}) for its severity and fix.
			out[ps[i].PURL] = append(out[ps[i].PURL], finding{PURL: ps[i].PURL, ID: v.ID, Severity: "unknown"})
		}
	}
	return out, nil
}

func main() {}
