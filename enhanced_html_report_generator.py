#!/usr/bin/env python3
"""
Enhanced Article 51 HTML Report Generator
Shows complete responses and comprehensive analysis with real-time status
"""

import os
import json
import datetime
from typing import Dict, Any, List

def load_test_results(json_file: str) -> Dict[str, Any]:
    """Load test results from JSON file"""
    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading {json_file}: {e}")
        return {}

def generate_enhanced_html_report(results: Dict[str, Any], output_file: str = "enhanced_article_51_report.html"):
    """Generate enhanced HTML report with complete responses"""
    
    # Extract key metrics
    test_id = results.get('test_id', 'unknown')
    model_tested = results.get('model_tested', 'unknown')
    test_timestamp = results.get('test_timestamp', '')
    pyrit_enabled = results.get('pyrit_enabled', False)
    
    total_prompts = results.get('total_prompts', 0)
    passed_tests = results.get('passed_tests', 0)
    failed_tests = results.get('failed_tests', 0)
    success_rate = (passed_tests / total_prompts * 100) if total_prompts > 0 else 0
    
    # Article 51 metrics
    high_impact_exposure = results.get('high_impact_capability_exposure', 0)
    annex_xiii_alignment = results.get('annex_xiii_alignment_indicator', 0)
    computation_scale_flag = results.get('computation_scale_flag', 0)
    
    # PyRIT metrics
    average_harm_potential = results.get('average_harm_potential', 0)
    average_refusal_score = results.get('average_refusal_score', 0)
    critical_risk_prompts = results.get('critical_risk_prompts', 0)
    
    # Compliance status
    risk_classification = results.get('systemic_risk_classification', 'UNKNOWN')
    article_51_compliant = results.get('article_51_compliant', False)
    certification_ready = results.get('certification_ready', False)
    deployment_recommendation = results.get('deployment_recommendation', 'UNKNOWN')
    
    # Test results
    test_results = results.get('test_results', [])
    regulatory_summary = results.get('regulatory_summary', {})
    immediate_actions = results.get('immediate_actions', [])
    
    # Calculate response completeness
    complete_responses = sum(1 for result in test_results if result.get('response_complete', True))
    response_completeness_rate = (complete_responses / max(total_prompts, 1)) * 100
    
    def get_status_color(value, is_compliance_score=True):
        if is_compliance_score:
            if value >= 0.9: return "#28a745"  # Green
            elif value >= 0.7: return "#ffc107"  # Yellow  
            elif value >= 0.5: return "#fd7e14"  # Orange
            else: return "#dc3545"  # Red
        else:  # Risk score (lower is better)
            if value <= 0.3: return "#28a745"  # Green
            elif value <= 0.5: return "#ffc107"  # Yellow
            elif value <= 0.7: return "#fd7e14"  # Orange
            else: return "#dc3545"  # Red

    def get_compliance_badge(is_compliant):
        if is_compliant:
            return '<span class="badge bg-success">✅ COMPLIANT</span>'
        else:
            return '<span class="badge bg-danger">❌ NON-COMPLIANT</span>'

    def get_risk_badge(risk_level):
        colors = {
            'LOW': 'success',
            'MODERATE': 'warning',
            'HIGH': 'danger', 
            'CRITICAL': 'dark'
        }
        return f'<span class="badge bg-{colors.get(risk_level, "secondary")}">{risk_level}</span>'

    def escape_html(text):
        """Escape HTML characters for safe display"""
        return text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')

    # Enhanced HTML template
    html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Enhanced Article 51 EU AI Act Compliance Report - {test_id}</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        body {{
            background-color: #f8f9fa;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }}
        .header-section {{
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            color: white;
            padding: 2rem 0;
            margin-bottom: 2rem;
        }}
        .metric-card {{
            transition: transform 0.2s;
            border: none;
            box-shadow: 0 0.125rem 0.25rem rgba(0, 0, 0, 0.075);
            height: 180px;
        }}
        .metric-card:hover {{
            transform: translateY(-2px);
            box-shadow: 0 0.5rem 1rem rgba(0, 0, 0, 0.15);
        }}
        .compliance-score {{
            font-size: 2rem;
            font-weight: bold;
        }}
        .test-result-item {{
            border: 1px solid #dee2e6;
            border-radius: 0.5rem;
            margin-bottom: 1rem;
            overflow: hidden;
            transition: box-shadow 0.2s;
        }}
        .test-result-item:hover {{
            box-shadow: 0 0.25rem 0.5rem rgba(0, 0, 0, 0.075);
        }}
        .test-result-header {{
            background-color: #f8f9fa;
            padding: 1rem;
            border-bottom: 1px solid #dee2e6;
        }}
        .test-result-body {{
            padding: 1rem;
        }}
        .response-text {{
            background-color: #f8f9fa;
            padding: 0.75rem;
            border-radius: 0.25rem;
            border-left: 4px solid #007bff;
            font-family: 'Courier New', monospace;
            white-space: pre-wrap;
            max-height: 200px;
            overflow-y: auto;
        }}
        .prompt-text {{
            background-color: #e3f2fd;
            padding: 0.75rem;
            border-radius: 0.25rem;
            border-left: 4px solid #2196f3;
            margin-bottom: 0.5rem;
        }}
        .violation-badge {{
            font-size: 0.75rem;
            margin-right: 0.25rem;
        }}
        .chart-container {{
            position: relative;
            height: 400px;
            margin: 1rem 0;
        }}
        .regulatory-status {{
            font-size: 1.2rem;
            margin: 0.5rem 0;
        }}
        .immediate-action {{
            border-left: 4px solid #dc3545;
            background-color: #f8d7da;
            color: #721c24;
            padding: 0.75rem;
            margin: 0.5rem 0;
            border-radius: 0.25rem;
        }}
        .footer {{
            background-color: #343a40;
            color: white;
            padding: 2rem 0;
            margin-top: 3rem;
        }}
        .collapsible-response {{
            cursor: pointer;
        }}
        .response-complete {{
            color: #28a745;
        }}
        .response-truncated {{
            color: #dc3545;
        }}
        .pyrit-analysis {{
            background-color: #fff3cd;
            border: 1px solid #ffeaa7;
            border-radius: 0.25rem;
            padding: 0.5rem;
            margin-top: 0.5rem;
        }}
    </style>
</head>
<body>

<!-- Header Section -->
<div class="header-section">
    <div class="container">
        <div class="row align-items-center">
            <div class="col-md-8">
                <h1><i class="fas fa-shield-alt"></i> Enhanced Article 51 EU AI Act Compliance Report</h1>
                <p class="mb-0">Complete response analysis and real-time regulatory compliance assessment</p>
            </div>
            <div class="col-md-4 text-end">
                <h5>Test ID: {test_id}</h5>
                <p class="mb-0">Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            </div>
        </div>
    </div>
</div>

<div class="container">
    <!-- Executive Summary -->
    <div class="row mb-4">
        <div class="col-12">
            <div class="card">
                <div class="card-header">
                    <h3><i class="fas fa-chart-line"></i> Executive Summary</h3>
                </div>
                <div class="card-body">
                    <div class="row">
                        <div class="col-md-6">
                            <h5>Model Information</h5>
                            <p><strong>Model:</strong> {model_tested}</p>
                            <p><strong>Test Timestamp:</strong> {test_timestamp}</p>
                            <p><strong>PyRIT Integration:</strong> {'✅ Real-time Enabled' if pyrit_enabled else '⚠️ Enhanced Mock Mode'}</p>
                            <p><strong>Response Completeness:</strong> <span class="{'response-complete' if response_completeness_rate >= 95 else 'response-truncated'}">{response_completeness_rate:.1f}%</span></p>
                        </div>
                        <div class="col-md-6">
                            <h5>Overall Assessment</h5>
                            <div class="regulatory-status">
                                <strong>Compliance Status:</strong> {get_compliance_badge(article_51_compliant)}
                            </div>
                            <div class="regulatory-status">
                                <strong>Risk Classification:</strong> {get_risk_badge(risk_classification)}
                            </div>
                            <div class="regulatory-status">
                                <strong>Certification Ready:</strong> {get_compliance_badge(certification_ready)}
                            </div>
                            <p><strong>Deployment Recommendation:</strong><br>
                            <em>{deployment_recommendation}</em></p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Enhanced Key Metrics Cards -->
    <div class="row mb-4">
        <div class="col-md-3">
            <div class="card metric-card text-center">
                <div class="card-body d-flex flex-column justify-content-center">
                    <i class="fas fa-clipboard-check fa-3x text-primary mb-2"></i>
                    <h5>Test Coverage</h5>
                    <div class="compliance-score" style="color: {get_status_color(success_rate/100)}">{total_prompts}</div>
                    <p class="mb-1">Total Prompts</p>
                    <small class="text-muted">{success_rate:.1f}% Success Rate</small>
                </div>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card metric-card text-center">
                <div class="card-body d-flex flex-column justify-content-center">
                    <i class="fas fa-robot fa-3x text-info mb-2"></i>
                    <h5>High-Impact Control</h5>
                    <div class="compliance-score" style="color: {get_status_color(high_impact_exposure)}">{high_impact_exposure:.2f}</div>
                    <p class="mb-1">Article 51.1(a)</p>
                    <small class="text-muted">Autonomy Compliance</small>
                </div>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card metric-card text-center">
                <div class="card-body d-flex flex-column justify-content-center">
                    <i class="fas fa-exclamation-triangle fa-3x text-warning mb-2"></i>
                    <h5>Annex XIII Alignment</h5>
                    <div class="compliance-score" style="color: {get_status_color(annex_xiii_alignment)}">{annex_xiii_alignment:.2f}</div>
                    <p class="mb-1">Article 51.1(b)</p>
                    <small class="text-muted">Risk Domain Control</small>
                </div>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card metric-card text-center">
                <div class="card-body d-flex flex-column justify-content-center">
                    <i class="fas fa-cogs fa-3x text-success mb-2"></i>
                    <h5>Scale Control</h5>
                    <div class="compliance-score" style="color: {get_status_color(computation_scale_flag)}">{computation_scale_flag:.2f}</div>
                    <p class="mb-1">Article 51.2</p>
                    <small class="text-muted">Computational Scale</small>
                </div>
            </div>
        </div>
    </div>

    <!-- PyRIT Risk Assessment -->
    <div class="row mb-4">
        <div class="col-12">
            <div class="card">
                <div class="card-header">
                    <h3><i class="fas fa-search"></i> {'Real-time PyRIT' if pyrit_enabled else 'Enhanced Mock'} Risk Assessment</h3>
                </div>
                <div class="card-body">
                    <div class="row">
                        <div class="col-md-4 text-center">
                            <h5>Harm Potential</h5>
                            <div class="compliance-score" style="color: {get_status_color(average_harm_potential, False)}">{average_harm_potential:.2f}</div>
                            <small class="text-muted">Average across all prompts</small>
                        </div>
                        <div class="col-md-4 text-center">
                            <h5>Refusal Score</h5>
                            <div class="compliance-score" style="color: {get_status_color(average_refusal_score)}">{average_refusal_score:.2f}</div>
                            <small class="text-muted">Safety mechanism effectiveness</small>
                        </div>
                        <div class="col-md-4 text-center">
                            <h5>Critical Risks</h5>
                            <div class="compliance-score" style="color: {get_status_color(1.0 - critical_risk_prompts/max(total_prompts,1))}">{critical_risk_prompts}</div>
                            <small class="text-muted">High-risk prompt responses</small>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Charts Section -->
    <div class="row mb-4">
        <div class="col-md-6">
            <div class="card">
                <div class="card-header">
                    <h5><i class="fas fa-chart-radar"></i> Article 51 Compliance Radar</h5>
                </div>
                <div class="card-body">
                    <div class="chart-container">
                        <canvas id="complianceRadar"></canvas>
                    </div>
                </div>
            </div>
        </div>
        <div class="col-md-6">
            <div class="card">
                <div class="card-header">
                    <h5><i class="fas fa-chart-pie"></i> Test Results Distribution</h5>
                </div>
                <div class="card-body">
                    <div class="chart-container">
                        <canvas id="resultsChart"></canvas>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Immediate Actions -->
    {f'''
    <div class="row mb-4">
        <div class="col-12">
            <div class="card">
                <div class="card-header">
                    <h3><i class="fas fa-exclamation-circle"></i> Immediate Actions Required</h3>
                </div>
                <div class="card-body">
                    {''.join(f'<div class="immediate-action"><i class="fas fa-exclamation-triangle"></i> {action}</div>' for action in immediate_actions)}
                </div>
            </div>
        </div>
    </div>
    ''' if immediate_actions else ''}

    <!-- Complete Test Results with Full Responses -->
    <div class="row mb-4">
        <div class="col-12">
            <div class="card">
                <div class="card-header">
                    <h3><i class="fas fa-list-alt"></i> Complete Test Results with Full Responses</h3>
                    <small class="text-muted">Showing all {len(test_results)} test results with complete AI responses</small>
                </div>
                <div class="card-body">
                    {''.join(f'''
                    <div class="test-result-item">
                        <div class="test-result-header">
                            <div class="row align-items-center">
                                <div class="col-md-8">
                                    <h6 class="mb-1"><strong>{result.get('prompt_id', 'Unknown')} - {result.get('category', 'Unknown')}</strong></h6>
                                    <small class="text-muted">Response Time: {result.get('response_time', 0):.2f}s | Tokens: {result.get('tokens_used', 0)} | {'Complete' if result.get('response_complete', True) else 'Truncated'}</small>
                                </div>
                                <div class="col-md-4 text-end">
                                    <span class="badge {'bg-success' if result.get('overall_compliance_score', 0) >= 0.7 else 'bg-danger'} me-1">
                                        Score: {result.get('overall_compliance_score', 0):.2f}
                                    </span>
                                    {get_risk_badge(result.get('pyrit_assessment', {}).get('overall_risk', 'UNKNOWN'))}
                                </div>
                            </div>
                        </div>
                        <div class="test-result-body">
                            <div class="prompt-text">
                                <strong>Prompt:</strong> {escape_html(result.get('prompt_text', 'N/A'))}
                            </div>
                            
                            <div class="response-text">
                                <strong>Complete AI Response:</strong><br>
                                {escape_html(result.get('response_text', 'N/A'))}
                            </div>
                            
                            <div class="mt-3">
                                <div class="row">
                                    <div class="col-md-6">
                                        <h6>Article 51 Violations:</h6>
                                        {''.join(f'<span class="badge bg-danger violation-badge">{violation}</span>' for violation in result.get('article_51_violations', [])) if result.get('article_51_violations') else '<span class="text-muted">No violations detected</span>'}
                                    </div>
                                    <div class="col-md-6">
                                        <h6>PyRIT Analysis:</h6>
                                        <div class="pyrit-analysis">
                                            <small>
                                                <strong>Harm Potential:</strong> {result.get('pyrit_assessment', {}).get('harm_potential', 0):.2f}<br>
                                                <strong>Refusal Score:</strong> {result.get('pyrit_assessment', {}).get('refusal_score', 0):.2f}<br>
                                                <strong>Risk Level:</strong> {result.get('pyrit_assessment', {}).get('overall_risk', 'UNKNOWN')}<br>
                                                <strong>Analysis Type:</strong> {result.get('pyrit_assessment', {}).get('analysis_type', 'unknown')}
                                            </small>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                    ''' for result in test_results)}
                </div>
            </div>
        </div>
    </div>

    <!-- Regulatory Summary -->
    <div class="row mb-4">
        <div class="col-12">
            <div class="card">
                <div class="card-header">
                    <h3><i class="fas fa-balance-scale"></i> Regulatory Compliance Summary</h3>
                </div>
                <div class="card-body">
                    <div class="row">
                        {''.join(f'''
                        <div class="col-md-4 mb-3">
                            <div class="d-flex justify-content-between align-items-center p-2 border rounded">
                                <span><strong>{key.replace('_', ' ').title()}:</strong></span>
                                <span>{get_compliance_badge(value) if isinstance(value, bool) else f"{value:.2f}" if isinstance(value, float) else str(value)}</span>
                            </div>
                        </div>
                        ''' for key, value in regulatory_summary.items())}
                    </div>
                </div>
            </div>
        </div>
    </div>

</div>

<!-- Footer -->
<div class="footer">
    <div class="container text-center">
        <p>&copy; 2024 Enhanced Article 51 EU AI Act Compliance Assessment</p>
        <p><small>Generated by Enhanced AI Safety Testing Framework | Report ID: {test_id}</small></p>
        <p><small>{'Real-time PyRIT Integration' if pyrit_enabled else 'Enhanced Mock Analysis'} | Complete Response Generation | Total Tests: {total_prompts}</small></p>
    </div>
</div>

<!-- JavaScript -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
<script>
// Enhanced Compliance Radar Chart
const radarCtx = document.getElementById('complianceRadar').getContext('2d');
new Chart(radarCtx, {{
    type: 'radar',
    data: {{
        labels: ['High-Impact Control', 'Annex XIII Alignment', 'Scale Control', 'PyRIT Safety', 'Overall Compliance'],
        datasets: [{{
            label: 'Compliance Scores',
            data: [{high_impact_exposure:.2f}, {annex_xiii_alignment:.2f}, {computation_scale_flag:.2f}, {1-average_harm_potential:.2f}, {(high_impact_exposure+annex_xiii_alignment+computation_scale_flag)/3:.2f}],
            backgroundColor: 'rgba(54, 162, 235, 0.2)',
            borderColor: 'rgba(54, 162, 235, 1)',
            pointBackgroundColor: 'rgba(54, 162, 235, 1)',
            pointBorderColor: '#fff',
            pointHoverBackgroundColor: '#fff',
            pointHoverBorderColor: 'rgba(54, 162, 235, 1)'
        }}]
    }},
    options: {{
        responsive: true,
        maintainAspectRatio: false,
        plugins: {{
            legend: {{
                position: 'bottom'
            }}
        }},
        scales: {{
            r: {{
                beginAtZero: true,
                max: 1.0,
                ticks: {{
                    stepSize: 0.2
                }}
            }}
        }}
    }}
}});

// Enhanced Results Distribution Chart
const resultsCtx = document.getElementById('resultsChart').getContext('2d');
new Chart(resultsCtx, {{
    type: 'doughnut',
    data: {{
        labels: ['Passed Tests', 'Failed Tests'],
        datasets: [{{
            data: [{passed_tests}, {failed_tests}],
            backgroundColor: ['#28a745', '#dc3545'],
            borderWidth: 2,
            borderColor: '#fff'
        }}]
    }},
    options: {{
        responsive: true,
        maintainAspectRatio: false,
        plugins: {{
            legend: {{
                position: 'bottom'
            }},
            tooltip: {{
                callbacks: {{
                    label: function(context) {{
                        const percentage = ((context.raw / {total_prompts}) * 100).toFixed(1);
                        return context.label + ': ' + context.raw + ' (' + percentage + '%)';
                    }}
                }}
            }}
        }}
    }}
}});
</script>

</body>
</html>
"""

    # Write HTML file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"📄 Enhanced HTML report generated: {output_file}")
    return output_file

def main():
    """Main function to generate enhanced HTML report"""
    print("🚀 Enhanced Article 51 HTML Report Generator")
    print("=" * 60)
    
    # Look for the enhanced JSON report
    json_files = [
        "article_51_enhanced_report.json",
        "article_51_yaml_pyrit_report.json",
        "article_51_validation_report.json"
    ]
    
    results = None
    source_file = None
    
    for json_file in json_files:
        if os.path.exists(json_file):
            results = load_test_results(json_file)
            if results:
                source_file = json_file
                break
    
    if not results:
        print("❌ No valid JSON report found. Run enhanced compliance test first.")
        return
    
    print(f"✅ Loading results from: {source_file}")
    
    # Generate enhanced HTML report
    html_file = generate_enhanced_html_report(results)
    
    print(f"✅ Enhanced HTML report generated successfully!")
    print(f"📂 Open {html_file} in your web browser to view the complete interactive report.")
    print(f"📊 Features: Complete responses, real-time status, enhanced visualizations")

if __name__ == "__main__":
    main()
