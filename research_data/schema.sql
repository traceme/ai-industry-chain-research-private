PRAGMA foreign_keys = ON;

CREATE TABLE metadata (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE input_files (
  path TEXT PRIMARY KEY, kind TEXT NOT NULL, sha256 TEXT NOT NULL,
  content TEXT NOT NULL
);
CREATE TABLE indicators (
  id TEXT PRIMARY KEY, constraint_id TEXT NOT NULL, metric TEXT NOT NULL,
  frequency TEXT NOT NULL, definition_path TEXT NOT NULL REFERENCES input_files(path),
  raw_json TEXT NOT NULL
);
CREATE TABLE scan_runs (
  scan_date TEXT PRIMARY KEY, input_path TEXT UNIQUE NOT NULL REFERENCES input_files(path),
  scope TEXT NOT NULL, raw_json TEXT NOT NULL
);
-- A reading is a version of a compound textual disposition, not a scalar observation.
-- Its date text is retained: review date must never become observation date.
CREATE TABLE reading_versions (
  id TEXT PRIMARY KEY, indicator_id TEXT NOT NULL REFERENCES indicators(id),
  reading TEXT NOT NULL, observation_date_raw TEXT NOT NULL, status_raw TEXT NOT NULL,
  first_imported_scan TEXT NOT NULL REFERENCES scan_runs(scan_date),
  UNIQUE (id, indicator_id)
);
CREATE TABLE scan_reviews (
  scan_date TEXT NOT NULL REFERENCES scan_runs(scan_date),
  indicator_id TEXT NOT NULL REFERENCES indicators(id), reading_id TEXT NOT NULL,
  metric TEXT NOT NULL, frequency TEXT NOT NULL, review_state TEXT NOT NULL,
  declared_changed INTEGER CHECK (declared_changed IN (0, 1)),
  carried_from_prior_import INTEGER CHECK (carried_from_prior_import IN (0, 1)),
  raw_json TEXT NOT NULL, PRIMARY KEY (scan_date, indicator_id),
  FOREIGN KEY (reading_id, indicator_id) REFERENCES reading_versions(id, indicator_id)
);
CREATE INDEX reviews_indicator_date ON scan_reviews(indicator_id, scan_date);
CREATE TABLE source_assets (
  id TEXT PRIMARY KEY, source_id TEXT NOT NULL REFERENCES sources(id),
  path TEXT UNIQUE NOT NULL, sha256 TEXT NOT NULL, retrieved_at TEXT NOT NULL,
  published_on TEXT, transport TEXT NOT NULL, raw_json TEXT NOT NULL
);
CREATE TABLE observations (
  id TEXT PRIMARY KEY, indicator_id TEXT REFERENCES indicators(id), subject TEXT NOT NULL,
  metric TEXT NOT NULL, value_json TEXT NOT NULL, unit TEXT NOT NULL,
  event_period TEXT NOT NULL, claim_type TEXT NOT NULL,
  source_asset_id TEXT NOT NULL REFERENCES source_assets(id), locator TEXT NOT NULL,
  recorded_at TEXT NOT NULL, raw_json TEXT NOT NULL
);
CREATE INDEX observations_subject_time ON observations(subject, recorded_at);
CREATE TABLE sources (
  id TEXT PRIMARY KEY, url TEXT UNIQUE NOT NULL,
  publisher_group TEXT, independence_status TEXT NOT NULL DEFAULT 'unassessed'
);
CREATE TABLE source_links (
  id TEXT PRIMARY KEY, source_id TEXT NOT NULL REFERENCES sources(id),
  input_path TEXT NOT NULL REFERENCES input_files(path), locator TEXT NOT NULL,
  role TEXT NOT NULL, indicator_id TEXT REFERENCES indicators(id), scan_date TEXT REFERENCES scan_runs(scan_date)
);
CREATE TABLE fetch_attempts (
  id TEXT PRIMARY KEY, source_id TEXT NOT NULL REFERENCES sources(id),
  scan_date TEXT NOT NULL REFERENCES scan_runs(scan_date), indicator_id TEXT NOT NULL REFERENCES indicators(id),
  retrieved_at TEXT, outcome TEXT, cache_path TEXT, expected_sha256 TEXT, raw_json TEXT NOT NULL
);
CREATE TABLE protocols (
  id TEXT NOT NULL, version TEXT NOT NULL, effective_at TEXT NOT NULL,
  registered_at TEXT NOT NULL, input_path TEXT UNIQUE NOT NULL REFERENCES input_files(path),
  site_key TEXT NOT NULL, supplier TEXT NOT NULL, customer TEXT NOT NULL,
  lower_bound_it_mw INTEGER NOT NULL CHECK(lower_bound_it_mw >= 0),
  exact_total_it_mw INTEGER CHECK(exact_total_it_mw >= 0),
  reported_on TEXT NOT NULL, event_period TEXT NOT NULL,
  independent_customer_confirmation INTEGER NOT NULL CHECK(independent_customer_confirmation IN (0,1)),
  previous_version TEXT, raw_json TEXT NOT NULL, PRIMARY KEY(id, version), UNIQUE(id, effective_at)
);
CREATE TABLE tranches (
  protocol_id TEXT NOT NULL, version TEXT NOT NULL, tranche TEXT NOT NULL,
  contract_it_mw INTEGER NOT NULL CHECK(contract_it_mw > 0), acceptance_state TEXT,
  accepted_lower_bound_it_mw INTEGER CHECK(accepted_lower_bound_it_mw >= 0),
  acceptance_event_period TEXT, equipment_ready_at TEXT, accepted_at TEXT,
  successful_tasks INTEGER, paid_gpu_hours TEXT, cash_receipts TEXT,
  unknown_reason TEXT, PRIMARY KEY(protocol_id, version, tranche),
  FOREIGN KEY(protocol_id, version) REFERENCES protocols(id, version)
);
CREATE TABLE protocol_tests (
  protocol_id TEXT NOT NULL, version TEXT NOT NULL, test_id TEXT NOT NULL,
  state TEXT NOT NULL, window_start TEXT, original_window_end TEXT, original_data_cutoff TEXT,
  threshold_it_mw INTEGER, raw_json TEXT NOT NULL,
  PRIMARY KEY(protocol_id, version, test_id),
  FOREIGN KEY(protocol_id, version) REFERENCES protocols(id, version)
);
CREATE TABLE audits (
  constraint_id TEXT PRIMARY KEY, dossier_path TEXT NOT NULL REFERENCES input_files(path),
  review_path TEXT NOT NULL REFERENCES input_files(path), audited_sha256 TEXT NOT NULL,
  imported_sha256 TEXT NOT NULL, matches_imported_version INTEGER NOT NULL CHECK(matches_imported_version IN(0,1)),
  reviewed_on TEXT NOT NULL, scope TEXT NOT NULL, verdict TEXT NOT NULL, raw_json TEXT NOT NULL
);
CREATE VIEW review_readings AS
SELECT r.scan_date, r.indicator_id, r.metric, r.frequency, r.review_state,
       v.reading, v.observation_date_raw, v.status_raw, v.first_imported_scan,
       r.reading_id, r.declared_changed, r.carried_from_prior_import
FROM scan_reviews r JOIN reading_versions v ON v.id = r.reading_id;
