CREATE TABLE IF NOT EXISTS `campaign`
(
    `id` VARCHAR(64) NOT NULL PRIMARY KEY,
    `name` VARCHAR(64) NOT NULL,
    `advertiser_id` VARCHAR(64) NOT NULL
);

CREATE TABLE IF NOT EXISTS `advertiser`
(
    `id` VARCHAR(64) NOT NULL PRIMARY KEY,
    `name` VARCHAR(64) NOT NULL
);

INSERT OR IGNORE INTO advertiser (id, name) VALUES ('112l1', 'Aperture Science');
INSERT OR IGNORE INTO advertiser (id, name) VALUES ('112l2', 'Weyland-Yutani');
INSERT OR IGNORE INTO advertiser (id, name) VALUES ('112l3', 'ACME');
INSERT OR IGNORE INTO advertiser (id, name) VALUES ('112l4', 'Los Pollos Hermanos');

INSERT OR IGNORE INTO campaign (id, name, advertiser_id) VALUES ('111l1', 'Sentry Turrets', '112l1');
INSERT OR IGNORE INTO campaign (id, name, advertiser_id) VALUES ('111l2', 'Pianos', '112l3');
INSERT OR IGNORE INTO campaign (id, name, advertiser_id) VALUES ('111l3', 'Material Emancipation Grills', '112l1');
INSERT OR IGNORE INTO campaign (id, name, advertiser_id) VALUES ('111l4', 'Walter-6 Synthetics', '112l2');
INSERT OR IGNORE INTO campaign (id, name, advertiser_id) VALUES ('111l5', 'Anvils', '112l3');
INSERT OR IGNORE INTO campaign (id, name, advertiser_id) VALUES ('111l6', 'Bio-Weapons Division', '112l2');
INSERT OR IGNORE INTO campaign (id, name, advertiser_id) VALUES ('111l7', 'Weighted Companion Cubes', '112l1');
INSERT OR IGNORE INTO campaign (id, name, advertiser_id) VALUES ('111l8', 'Crystal Blue', '112l4');
INSERT OR IGNORE INTO campaign (id, name, advertiser_id) VALUES ('111l9', 'Curly Fries', '112l4');
