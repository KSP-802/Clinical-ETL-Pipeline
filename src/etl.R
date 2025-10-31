dm <- read.csv("data/dm.csv", stringsAsFactors=FALSE)
write.csv(dm, "outputs/raw_dm_copy.csv", row.names=FALSE)
cat("✅ R wrote outputs/raw_dm_copy.csv\n")
