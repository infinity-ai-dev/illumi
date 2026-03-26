-- ============================================================================
-- ILLUMI Framework - Schema SQL para Supabase
-- Multi-tenant: isolamento por tenant_id em todas as tabelas
-- Baseado nos documentos CLA-01 (03/03/2026)
-- ============================================================================

-- Habilitar extensoes necessarias
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- ============================================================================
-- 1. TENANTS (Clientes do framework)
-- ============================================================================
CREATE TABLE tenants (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name TEXT NOT NULL,
    slug TEXT UNIQUE NOT NULL,
    business_segment TEXT, -- ex: infoprodutor, ecommerce, clinica
    whatsapp_provider TEXT DEFAULT 'data_crazy', -- data_crazy | manychat
    whatsapp_api_key TEXT,
    whatsapp_phone_number TEXT,
    active BOOLEAN DEFAULT TRUE,
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- ============================================================================
-- 2. PROJETOS (Cada tenant pode ter multiplos projetos/automacoes)
-- ============================================================================
CREATE TABLE projects (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    description TEXT,
    project_type TEXT NOT NULL, -- sales_recovery | followup | dispatch | full
    status TEXT DEFAULT 'setup', -- setup | active | paused | archived
    cloud_md TEXT, -- contexto do projeto em markdown
    config JSONB DEFAULT '{}',
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_projects_tenant ON projects(tenant_id);

-- ============================================================================
-- 3. PROMPTS (Banco de prompts por projeto, versionados)
-- ============================================================================
CREATE TABLE prompts (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    project_id UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    role TEXT NOT NULL, -- system | user | assistant
    content TEXT NOT NULL,
    module TEXT NOT NULL, -- sales_recovery | followup | dispatch | cs_feedback | prompt_engineer
    version INTEGER DEFAULT 1,
    active BOOLEAN DEFAULT TRUE,
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_prompts_project ON prompts(project_id);
CREATE INDEX idx_prompts_module ON prompts(module);

-- ============================================================================
-- 4. CONVERSAS (Historico de conversas WhatsApp)
-- ============================================================================
CREATE TABLE conversations (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    project_id UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
    contact_phone TEXT NOT NULL,
    contact_name TEXT,
    status TEXT DEFAULT 'active', -- active | closed | abandoned | converted
    channel TEXT DEFAULT 'whatsapp',
    started_at TIMESTAMPTZ DEFAULT NOW(),
    last_message_at TIMESTAMPTZ DEFAULT NOW(),
    metadata JSONB DEFAULT '{}'
);

CREATE INDEX idx_conversations_tenant ON conversations(tenant_id);
CREATE INDEX idx_conversations_contact ON conversations(contact_phone);
CREATE INDEX idx_conversations_status ON conversations(status);

-- ============================================================================
-- 5. MENSAGENS (Mensagens individuais dentro de conversas)
-- ============================================================================
CREATE TABLE messages (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    conversation_id UUID NOT NULL REFERENCES conversations(id) ON DELETE CASCADE,
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    direction TEXT NOT NULL, -- inbound | outbound
    content TEXT NOT NULL,
    message_type TEXT DEFAULT 'text', -- text | image | audio | document | template
    whatsapp_message_id TEXT,
    llm_model TEXT, -- qual modelo gerou a resposta
    llm_tokens_input INTEGER,
    llm_tokens_output INTEGER,
    sent_at TIMESTAMPTZ DEFAULT NOW(),
    delivered_at TIMESTAMPTZ,
    read_at TIMESTAMPTZ,
    metadata JSONB DEFAULT '{}'
);

CREATE INDEX idx_messages_conversation ON messages(conversation_id);
CREATE INDEX idx_messages_tenant ON messages(tenant_id);
CREATE INDEX idx_messages_sent ON messages(sent_at);

-- ============================================================================
-- 6. CONTATOS (CRM basico dos contatos por tenant)
-- ============================================================================
CREATE TABLE contacts (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    phone TEXT NOT NULL,
    name TEXT,
    email TEXT,
    tags TEXT[] DEFAULT '{}',
    stage TEXT DEFAULT 'lead', -- lead | qualified | customer | churned
    total_purchases NUMERIC(12,2) DEFAULT 0,
    last_purchase_at TIMESTAMPTZ,
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(tenant_id, phone)
);

CREATE INDEX idx_contacts_tenant ON contacts(tenant_id);
CREATE INDEX idx_contacts_stage ON contacts(stage);

-- ============================================================================
-- 7. RECUPERACAO DE VENDAS (Modulo core - T007)
-- ============================================================================
CREATE TABLE sales_recovery_campaigns (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    project_id UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    trigger_event TEXT NOT NULL, -- cart_abandoned | payment_failed | checkout_dropped
    delay_minutes INTEGER DEFAULT 30,
    max_attempts INTEGER DEFAULT 3,
    active BOOLEAN DEFAULT TRUE,
    prompt_id UUID REFERENCES prompts(id),
    config JSONB DEFAULT '{}',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE sales_recovery_events (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    campaign_id UUID NOT NULL REFERENCES sales_recovery_campaigns(id) ON DELETE CASCADE,
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    contact_id UUID REFERENCES contacts(id),
    contact_phone TEXT NOT NULL,
    event_type TEXT NOT NULL, -- cart_abandoned | payment_failed | checkout_dropped
    event_data JSONB DEFAULT '{}',
    status TEXT DEFAULT 'pending', -- pending | processing | sent | converted | failed | expired
    attempt_count INTEGER DEFAULT 0,
    recovered_value NUMERIC(12,2),
    created_at TIMESTAMPTZ DEFAULT NOW(),
    processed_at TIMESTAMPTZ,
    converted_at TIMESTAMPTZ
);

CREATE INDEX idx_recovery_events_tenant ON sales_recovery_events(tenant_id);
CREATE INDEX idx_recovery_events_status ON sales_recovery_events(status);
CREATE INDEX idx_recovery_events_created ON sales_recovery_events(created_at);

-- ============================================================================
-- 8. DISPAROS (Modulo de broadcast/campanhas - T008)
-- ============================================================================
CREATE TABLE dispatch_campaigns (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    project_id UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    template_name TEXT,
    target_tags TEXT[] DEFAULT '{}',
    target_stages TEXT[] DEFAULT '{}',
    scheduled_at TIMESTAMPTZ,
    status TEXT DEFAULT 'draft', -- draft | scheduled | sending | completed | cancelled
    total_recipients INTEGER DEFAULT 0,
    total_sent INTEGER DEFAULT 0,
    total_delivered INTEGER DEFAULT 0,
    total_read INTEGER DEFAULT 0,
    total_replied INTEGER DEFAULT 0,
    config JSONB DEFAULT '{}',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE dispatch_messages (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    campaign_id UUID NOT NULL REFERENCES dispatch_campaigns(id) ON DELETE CASCADE,
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    contact_id UUID REFERENCES contacts(id),
    contact_phone TEXT NOT NULL,
    status TEXT DEFAULT 'pending', -- pending | sent | delivered | read | replied | failed
    sent_at TIMESTAMPTZ,
    delivered_at TIMESTAMPTZ,
    read_at TIMESTAMPTZ,
    error_message TEXT,
    metadata JSONB DEFAULT '{}'
);

CREATE INDEX idx_dispatch_messages_campaign ON dispatch_messages(campaign_id);
CREATE INDEX idx_dispatch_messages_status ON dispatch_messages(status);

-- ============================================================================
-- 9. FOLLOW-UP (Sequencias automatizadas)
-- ============================================================================
CREATE TABLE followup_sequences (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    project_id UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    trigger_event TEXT NOT NULL, -- post_sale | post_webinar | post_meeting | manual
    active BOOLEAN DEFAULT TRUE,
    config JSONB DEFAULT '{}',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE followup_steps (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    sequence_id UUID NOT NULL REFERENCES followup_sequences(id) ON DELETE CASCADE,
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    step_order INTEGER NOT NULL,
    delay_hours INTEGER DEFAULT 24,
    prompt_id UUID REFERENCES prompts(id),
    message_template TEXT,
    condition JSONB DEFAULT '{}', -- condicoes para executar o step
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE followup_enrollments (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    sequence_id UUID NOT NULL REFERENCES followup_sequences(id) ON DELETE CASCADE,
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    contact_id UUID REFERENCES contacts(id),
    contact_phone TEXT NOT NULL,
    current_step INTEGER DEFAULT 0,
    status TEXT DEFAULT 'active', -- active | completed | paused | cancelled
    enrolled_at TIMESTAMPTZ DEFAULT NOW(),
    completed_at TIMESTAMPTZ,
    metadata JSONB DEFAULT '{}'
);

CREATE INDEX idx_followup_enrollments_status ON followup_enrollments(status);

-- ============================================================================
-- 10. CS/FEEDBACK (Agente de Customer Success - T011)
-- ============================================================================
CREATE TABLE cs_changelog (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    project_id UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
    change_type TEXT NOT NULL, -- feature | bugfix | improvement | config
    description TEXT NOT NULL,
    technical_details TEXT,
    human_summary TEXT, -- resumo em linguagem natural para o cliente
    notified BOOLEAN DEFAULT FALSE,
    notified_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_cs_changelog_tenant ON cs_changelog(tenant_id);
CREATE INDEX idx_cs_changelog_notified ON cs_changelog(notified);

-- ============================================================================
-- 11. METRICAS E ANALYTICS
-- ============================================================================
CREATE TABLE agent_executions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    project_id UUID REFERENCES projects(id),
    agent_type TEXT NOT NULL, -- router | sales_recovery | followup | dispatch | cs_feedback | prompt_engineer
    llm_model TEXT NOT NULL,
    tokens_input INTEGER DEFAULT 0,
    tokens_output INTEGER DEFAULT 0,
    cost_usd NUMERIC(10,6) DEFAULT 0,
    duration_ms INTEGER DEFAULT 0,
    success BOOLEAN DEFAULT TRUE,
    error_message TEXT,
    input_summary TEXT,
    output_summary TEXT,
    metadata JSONB DEFAULT '{}',
    executed_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_agent_executions_tenant ON agent_executions(tenant_id);
CREATE INDEX idx_agent_executions_type ON agent_executions(agent_type);
CREATE INDEX idx_agent_executions_date ON agent_executions(executed_at);

-- ============================================================================
-- 12. CONFIGURACAO DE LLM POR TENANT
-- ============================================================================
CREATE TABLE llm_configs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    tenant_id UUID REFERENCES tenants(id) ON DELETE CASCADE, -- NULL = config global
    model_name TEXT NOT NULL, -- grok-4.1 | gemini-3 | gpt-4o | glm-4.5
    provider TEXT NOT NULL, -- xai | google | openai | local
    api_key_encrypted TEXT,
    priority INTEGER DEFAULT 0, -- ordem no fallback chain (0 = primario)
    max_tokens INTEGER DEFAULT 4096,
    temperature NUMERIC(3,2) DEFAULT 0.7,
    enabled BOOLEAN DEFAULT TRUE,
    cost_per_1k_input NUMERIC(10,6),
    cost_per_1k_output NUMERIC(10,6),
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_llm_configs_tenant ON llm_configs(tenant_id);
CREATE INDEX idx_llm_configs_priority ON llm_configs(priority);

-- ============================================================================
-- 13. ROW LEVEL SECURITY (RLS) - Isolamento multi-tenant
-- ============================================================================

ALTER TABLE tenants ENABLE ROW LEVEL SECURITY;
ALTER TABLE projects ENABLE ROW LEVEL SECURITY;
ALTER TABLE prompts ENABLE ROW LEVEL SECURITY;
ALTER TABLE conversations ENABLE ROW LEVEL SECURITY;
ALTER TABLE messages ENABLE ROW LEVEL SECURITY;
ALTER TABLE contacts ENABLE ROW LEVEL SECURITY;
ALTER TABLE sales_recovery_campaigns ENABLE ROW LEVEL SECURITY;
ALTER TABLE sales_recovery_events ENABLE ROW LEVEL SECURITY;
ALTER TABLE dispatch_campaigns ENABLE ROW LEVEL SECURITY;
ALTER TABLE dispatch_messages ENABLE ROW LEVEL SECURITY;
ALTER TABLE followup_sequences ENABLE ROW LEVEL SECURITY;
ALTER TABLE followup_steps ENABLE ROW LEVEL SECURITY;
ALTER TABLE followup_enrollments ENABLE ROW LEVEL SECURITY;
ALTER TABLE cs_changelog ENABLE ROW LEVEL SECURITY;
ALTER TABLE agent_executions ENABLE ROW LEVEL SECURITY;
ALTER TABLE llm_configs ENABLE ROW LEVEL SECURITY;

-- Politica para service role (backend) - acesso total
CREATE POLICY "Service role full access" ON tenants FOR ALL USING (TRUE);
CREATE POLICY "Service role full access" ON projects FOR ALL USING (TRUE);
CREATE POLICY "Service role full access" ON prompts FOR ALL USING (TRUE);
CREATE POLICY "Service role full access" ON conversations FOR ALL USING (TRUE);
CREATE POLICY "Service role full access" ON messages FOR ALL USING (TRUE);
CREATE POLICY "Service role full access" ON contacts FOR ALL USING (TRUE);
CREATE POLICY "Service role full access" ON sales_recovery_campaigns FOR ALL USING (TRUE);
CREATE POLICY "Service role full access" ON sales_recovery_events FOR ALL USING (TRUE);
CREATE POLICY "Service role full access" ON dispatch_campaigns FOR ALL USING (TRUE);
CREATE POLICY "Service role full access" ON dispatch_messages FOR ALL USING (TRUE);
CREATE POLICY "Service role full access" ON followup_sequences FOR ALL USING (TRUE);
CREATE POLICY "Service role full access" ON followup_steps FOR ALL USING (TRUE);
CREATE POLICY "Service role full access" ON followup_enrollments FOR ALL USING (TRUE);
CREATE POLICY "Service role full access" ON cs_changelog FOR ALL USING (TRUE);
CREATE POLICY "Service role full access" ON agent_executions FOR ALL USING (TRUE);
CREATE POLICY "Service role full access" ON llm_configs FOR ALL USING (TRUE);

-- ============================================================================
-- 14. FUNCOES UTILITARIAS
-- ============================================================================

-- Funcao para atualizar updated_at automaticamente
CREATE OR REPLACE FUNCTION update_updated_at()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Triggers de updated_at
CREATE TRIGGER trigger_tenants_updated_at BEFORE UPDATE ON tenants FOR EACH ROW EXECUTE FUNCTION update_updated_at();
CREATE TRIGGER trigger_projects_updated_at BEFORE UPDATE ON projects FOR EACH ROW EXECUTE FUNCTION update_updated_at();
CREATE TRIGGER trigger_prompts_updated_at BEFORE UPDATE ON prompts FOR EACH ROW EXECUTE FUNCTION update_updated_at();
CREATE TRIGGER trigger_contacts_updated_at BEFORE UPDATE ON contacts FOR EACH ROW EXECUTE FUNCTION update_updated_at();

-- Funcao para calcular custo de tokens por tenant
CREATE OR REPLACE FUNCTION get_tenant_token_cost(p_tenant_id UUID, p_start_date TIMESTAMPTZ DEFAULT NOW() - INTERVAL '30 days', p_end_date TIMESTAMPTZ DEFAULT NOW())
RETURNS TABLE(total_tokens_input BIGINT, total_tokens_output BIGINT, total_cost_usd NUMERIC, by_model JSONB) AS $$
BEGIN
    RETURN QUERY
    SELECT
        SUM(ae.tokens_input)::BIGINT,
        SUM(ae.tokens_output)::BIGINT,
        SUM(ae.cost_usd),
        jsonb_agg(jsonb_build_object(
            'model', ae.llm_model,
            'tokens_input', ae.tokens_input,
            'tokens_output', ae.tokens_output,
            'cost_usd', ae.cost_usd
        ))
    FROM agent_executions ae
    WHERE ae.tenant_id = p_tenant_id
      AND ae.executed_at BETWEEN p_start_date AND p_end_date
    GROUP BY ae.tenant_id;
END;
$$ LANGUAGE plpgsql;
