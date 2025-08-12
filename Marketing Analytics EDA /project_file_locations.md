# Project File Locations - Marketing Analytics EDA

## Generated Visualization Files (Complete Suite)

### Primary Analysis Visualizations

#### 1. Customer Demographics and Distributions
**File**: `income_distribution.png`
- **Location**: `/Marketing Analytics EDA/income_distribution.png`
- **Purpose**: Customer income distribution analysis with statistical overlay
- **Content**: Histogram showing income tiers, median markers, outlier identification
- **Business Use**: Customer segmentation, pricing strategy, market positioning

**File**: `all_variables_boxplots.png`  
- **Location**: `/Marketing Analytics EDA/all_variables_boxplots.png`
- **Purpose**: Comprehensive overview of all numeric variables
- **Content**: Multi-panel boxplot grid with outlier identification
- **Business Use**: Data quality assessment, variable selection, outlier investigation

**File**: `year_birth_cleaned_boxplot.png`
- **Location**: `/Marketing Analytics EDA/year_birth_cleaned_boxplot.png`  
- **Purpose**: Age demographics after data cleaning
- **Content**: Boxplot of customer birth years with outliers filtered
- **Business Use**: Generation-based marketing, age-targeted campaigns

#### 2. Advanced Correlation Analysis Suite
**File**: `correlation_heatmap_clustered.png`
- **Location**: `/Marketing Analytics EDA/correlation_heatmap_clustered.png`
- **Purpose**: Comprehensive correlation matrix with hierarchical clustering
- **Content**: Full correlation heatmap with dendrograms, color-coded relationships
- **Business Use**: Variable relationship discovery, customer behavior pattern identification

**File**: `correlation_heatmap_key_features.png`
- **Location**: `/Marketing Analytics EDA/correlation_heatmap_key_features.png`
- **Purpose**: Focused view of strongest correlations (top 5 positive/negative)
- **Content**: Simplified heatmap highlighting most important relationships
- **Business Use**: Executive summary, key insights presentation, strategic planning

#### 3. Customer Behavior Relationship Analysis
**File**: `income_vs_spending_relationship.png`
- **Location**: `/Marketing Analytics EDA/income_vs_spending_relationship.png`
- **Purpose**: Income-spending relationship with outlier handling
- **Content**: Scatter plot with trend line, correlation coefficient (r=0.79)
- **Business Use**: Revenue forecasting, customer lifetime value prediction

**File**: `dependents_vs_spending_boxplot.png`
- **Location**: `/Marketing Analytics EDA/dependents_vs_spending_boxplot.png`
- **Purpose**: Family size impact on total spending behavior
- **Content**: Boxplot comparing spending across different dependent counts
- **Business Use**: Family-targeted marketing, budget allocation strategies

**File**: `dependents_vs_deals_boxplot.png`
- **Location**: `/Marketing Analytics EDA/dependents_vs_deals_boxplot.png`
- **Purpose**: Price sensitivity analysis by family structure
- **Content**: Boxplot showing deal purchases vs number of dependents
- **Business Use**: Promotional strategy, deal campaign targeting

#### 4. Campaign Effectiveness Analysis
**File**: `total_campaigns_vs_income.png`
- **Location**: `/Marketing Analytics EDA/total_campaigns_vs_income.png`
- **Purpose**: Campaign acceptance rates across income levels
- **Content**: Boxplot analysis with income filtering (<$200K)
- **Business Use**: Campaign budget allocation, income-based targeting

**File**: `total_campaigns_vs_dependents.png`
- **Location**: `/Marketing Analytics EDA/total_campaigns_vs_dependents.png`
- **Purpose**: Family structure impact on campaign responsiveness
- **Content**: Boxplot comparing campaign acceptance by dependent count
- **Business Use**: Family marketing strategies, campaign personalization

#### 5. Digital Behavior Investigation
**File**: `web_visits_vs_web_purchases.png`
- **Location**: `/Marketing Analytics EDA/web_visits_vs_web_purchases.png`
- **Purpose**: Web engagement to purchase conversion analysis
- **Content**: Scatter plot mapping site visits to online purchases
- **Business Use**: Website optimization, digital marketing ROI, conversion improvement

**File**: `web_visits_vs_deals_purchased.png`
- **Location**: `/Marketing Analytics EDA/web_visits_vs_deals_purchased.png`
- **Purpose**: Investigation of deal-hunting behavior on website
- **Content**: Scatter plot testing correlation between web visits and deal purchases
- **Business Use**: Web-based promotional strategy, deal discovery optimization

## File Management System

### Directory Structure
```
Marketing Analytics EDA/
├── income_distribution.png                    # Customer income analysis
├── all_variables_boxplots.png                # Comprehensive variable overview  
├── year_birth_cleaned_boxplot.png            # Age demographics (cleaned)
├── correlation_heatmap_clustered.png         # Full correlation analysis
├── correlation_heatmap_key_features.png      # Key correlations focus
├── income_vs_spending_relationship.png       # Income-spending relationship
├── dependents_vs_spending_boxplot.png        # Family spending analysis
├── dependents_vs_deals_boxplot.png           # Family deal sensitivity
├── total_campaigns_vs_income.png             # Campaign response by income
├── total_campaigns_vs_dependents.png         # Campaign response by family size
├── web_visits_vs_web_purchases.png          # Web behavior analysis
└── web_visits_vs_deals_purchased.png        # Deal-hunting investigation
```

### Path Management Implementation
- **Base Directory**: Determined by script location using `os.path.dirname(os.path.abspath(__file__))`
- **File Joining**: All paths constructed using `os.path.join()` for cross-platform compatibility
- **Verification**: Each file save operation confirms successful creation with full path output
- **Error Handling**: Path existence verification before save operations

## File Specifications and Technical Details

### Image Format Standards
- **Format**: PNG (high quality, lossless compression)
- **Resolution**: High-DPI suitable for presentations and reports
- **Color Scheme**: Professional matplotlib styling with consistent color palettes
- **Size Optimization**: Balanced for quality vs file size for easy sharing

### Naming Convention Logic
- **Descriptive Names**: Clear indication of analysis type and variables
- **Consistent Pattern**: `[variables]_vs_[variables]_[chart_type].png` format
- **Business Context**: Names reflect business questions being answered
- **Sorting Friendly**: Alphabetical ordering groups related analyses

### File Dependencies and Relationships
- **Sequential Analysis**: Some charts build on insights from previous analyses
- **Data Filtering**: Income filtering (<$200K) applied consistently across related charts
- **Statistical Correlation**: Cross-references between correlation heatmaps and individual relationship plots
- **Business Narrative**: File sequence tells complete customer analysis story

## Usage Guidelines for Generated Files

### Presentation Ready Files
All files are formatted for immediate use in:
- **Executive Presentations**: High-quality resolution and professional styling
- **Business Reports**: Clear legends and axis labels for standalone interpretation
- **Marketing Strategy Documents**: Business insights embedded in chart titles and annotations
- **Data Science Portfolio**: Technical accuracy with statistical measures displayed

### File Maintenance and Updates
- **Version Control**: Each regeneration overwrites previous versions
- **Backup Considerations**: Original files should be backed up before script re-execution
- **Update Tracking**: File modification timestamps track when analysis was last performed
- **Documentation Sync**: This location guide updated whenever new files are generated

### Access and Sharing Protocols
- **File Permissions**: Standard read permissions for team access
- **Sharing Format**: PNG files compatible with all presentation and document platforms
- **Quality Preservation**: High resolution maintained for printing and large display use
- **Metadata Retention**: Statistical results and parameters embedded in file names and titles

## Integration with Analysis Pipeline

### Input Dependencies
- **Data Source**: Analysis depends on cleaned marketing dataset
- **Column Requirements**: Specific columns must exist (Income, MntTotal, NumDependents, etc.)
- **Data Quality**: Pre-processing filters applied for realistic business analysis

### Output Utilization
- **Business Intelligence**: Files feed into broader marketing strategy development
- **Performance Monitoring**: Baseline establishment for ongoing campaign effectiveness measurement
- **Strategic Planning**: Visual insights inform budget allocation and targeting decisions
- **Reporting Automation**: Files ready for integration into automated reporting systems